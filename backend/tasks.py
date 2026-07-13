from celery_worker import celery_app
from email import encoders
from email.mime.base import MIMEBase
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from flask import render_template
import smtplib
from models import *

SERVER_SMTP_HOST = 'localhost' 
SERVER_SMTP_PORT = 1025
SENDER_ADDRESS = 'revathi@gmail.com'
SENDER_PASSWORD = ''

def send_email(to_address, subject,message,content='text',attachment=None):
    msg = MIMEMultipart()
    msg['To'] = to_address
    msg['From'] = SENDER_ADDRESS
    msg['Subject'] = subject
    if content == 'html':
        msg.attach(MIMEText(message,'html'))
    else:
        msg.attach(MIMEText(message,'plain'))
    
    if attachment:
        with open(attachment,'rb') as a:
            part = MIMEBase('application','octet-stream')
            part.set_payload(a.read())
        encoders.encode_base64(part)
        part.add_header("Content-Disposition",f"attachment: filename={attachment}")
        msg.attach(part)
    s = smtplib.SMTP(host=SERVER_SMTP_HOST, port=SERVER_SMTP_PORT )
    s.login(SENDER_ADDRESS,SENDER_PASSWORD)
    s.send_message(msg)
    s.quit()
    return True

@celery_app.task
def send_monthly_report():
    admin = User.query.filter_by(role='admin').first()
    if not admin:
        return "No admin user found"
    applications = Application.query.all()
    applications_data = []
    for appl in applications:
        student = Student.query.get(appl.student_id)
        drive = PlacementDrive.query.get(appl.drive_id)
        company = Company.query.get(drive.company_id)
        applications_data.append({
            'student_name':student.student_name,
            'company_name':company.company_name,
            'job_position':drive.job_title,
            'application_status':appl.application_status
        })
    drives = PlacementDrive.query.all()
    n_drives = sum(1 for drive in drives)
    n_applied = sum(1 for application in applications if application.status=='applied')
    n_selected = sum(1 for application in applications if application.status=='selected')
    data = [n_drives,n_applied,n_selected]
    html = render_template('monthly_report.html',applications=applications_data,data = data)
    send_email(admin.email,"Monthly Report",html,content='html')
    return "Monthly report sent to admin"

@celery_app.task
def send_daily_remainder():
    active_drives = PlacementDrive.query.filter_by(drive_status='active').all()
    students = Student.query.filter_by(student_status='active').all()
    for drive in active_drives:
        for student in students:
            send_email(student.student_email,"Daily Remainder",f"Dear {student.student_name}, There is an ongoing drive for the position of - {drive.job_titile}, hosted by the company - {drive.company.company_name}. The deadline is on - {drive.application_deadline}. Do Apply, if interested")
    return "Daily remainder of each active drive sent to each active student"

@celery_app.task
def export_csv_application(email):
    stud = Student.query.filter_by(student_email=email).first()
    applications = Application.query.filter_by(student_id = stud.student_id).all()
    application_data=[]
    for application in applications:
        drive = PlacementDrive.query.get(application.drive_id)
        company = drive.company
        if application.application_status!='selected':
            application_data.append({
            'company_name':company.company_name,
            'job_position':drive.job_title,
            'required_skills':drive.required_skills,
            'salary':drive.salary,
            'application_status': application.application_status
        })
        else:
            application_data.append({
            'company_name':company.company_name,
            'job_position':drive.job_title,
            'required_skills':drive.required_skills,
            'salary':drive.salary,
            'application_status': application.application_status,
            'joining_date':Placement.query.filter_by(application_id=application.application_id).first().joining_date
        })
    html = render_template('export.html',applications=application_data,name = stud.student_name)
    send_email(stud.email,"Your Application Details",html,content=html)
    return "Application Data sent to user"