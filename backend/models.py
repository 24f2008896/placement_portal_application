from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()

class User(db.Model):
    user_id = db.Column(db.Integer,primary_key=True)
    username = db.Column(db.String(80),nullable=False)
    email = db.Column(db.String(100),unique=True,nullable=False)
    password = db.Column(db.String(255),nullable=False)
    role = db.Column(db.String(40),nullable=False)
    profile_status = db.Column(db.String(40),nullable=False,default='not_created')

class Company(db.Model):
    company_id=db.Column(db.Integer,primary_key=True)
    company_name = db.Column(db.String(80),unique=True,nullable=False)
    company_industry = db.Column(db.String(80),nullable=False)
    company_location =db.Column(db.String(80),nullable=False)
    company_email = db.Column(db.String(100),db.ForeignKey('user.email'))
    hr_contact = db.Column(db.Integer,unique=True,nullable=False)
    website = db.Column(db.String(80),unique=True,nullable=False)
    company_status = db.Column(db.String(40),nullable=False,default='not_approved')

class Student(db.Model):
    student_id = db.Column(db.Integer,primary_key=True)
    student_name = db.Column(db.String(80),nullable=False,unique=True)
    student_email = db.Column(db.String(100),db.ForeignKey('user.email'))
    department=db.Column(db.String(100),nullable=False)
    cgpa = db.Column(db.Float,nullable=False)
    year_of_graduation=db.Column(db.Integer,nullable=False)
    skills = db.Column(db.Text,nullable=False)
    student_status = db.Column(db.String(40),nullable=False,default='active')

class PlacementDrive(db.Model):
    drive_id=db.Column(db.Integer,primary_key=True)
    company_id=db.Column(db.Integer,db.ForeignKey('company.company_id'))
    job_title = db.Column(db.String(100),nullable=False)
    job_description = db.Column(db.Text,nullable=False)
    job_location = db.Column(db.String(80),nullable=False)
    branch = db.Column(db.String(100),nullable=False)
    salary = db.Column(db.Integer,nullable=False)
    required_skills = db.Column(db.Text,nullable=False)
    required_cgpa = db.Column(db.Float)
    required_graduation_year = db.Column(db.Integer,nullable=False)
    application_deadline = db.Column(db.Date,nullable=False)
    drive_status = db.Column(db.String(40),nullable=False,default='not_approved')
    company = db.relationship('Company',backref='placement_drives')

class Application(db.Model):
    application_id = db.Column(db.Integer,primary_key=True)
    student_id = db.Column(db.Integer,db.ForeignKey('student.student_id'))
    drive_id = db.Column(db.Integer,db.ForeignKey('placement_drive.drive_id'))
    application_date = db.Column(db.Date,nullable=False)
    application_status= db.Column(db.String(40),nullable=False,default='applied')
    feedback=db.Column(db.Text,nullable=False)
    student = db.relationship('Student',backref='applications')

class Placement(db.Model):
    placement_id = db.Column(db.Integer,primary_key=True)
    drive_id = db.Column(db.Integer,db.ForeignKey('placement_drive.drive_id'))
    application_id = db.Column(db.Integer,db.ForeignKey('application.application_id'))
    position = db.Column(db.String(100),db.ForeignKey('placement_drive.job_title'))
    salary = db.Column(db.Integer,db.ForeignKey('placement_drive.salary'))
    joining_date = db.Column(db.Date,nullable=False)
    application = db.relationship('Application',backref=db.backref('placement',uselist=False))