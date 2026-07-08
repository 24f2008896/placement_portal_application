from models import *
from flask import jsonify, request
from flask_jwt_extended import jwt_required,get_jwt

def AdminRoutes(app):
    @app.route('/api/admin/students/get',methods=['GET'])
    @jwt_required()
    def get_students():
        if get_jwt().get('role')!='admin':
            return jsonify({'message':'Admin access required'}),403
        students = Student.query.all()
        data=[]
        for student in students:
            d={
                'student_id':student.student_id,
                'student_name':student.student_name,
                'student_email':student.student_email,
                'department':student.department,
                'cgpa':student.cgpa,
                'year_of_graduation':student.year_of_graduation,
                'student_status':student.student_status
            }
            data.append(d)
        return jsonify(data),200
    
    @app.route('/api/admin/companies/get',methods=['GET'])
    @jwt_required()
    def get_comapnies():
        if get_jwt().get('role')!='admin':
            return jsonify({'message':'Admin access required'}),403
        companies = Company.query.all()
        data=[]
        for company in companies:
            d={
                'company_id':company.company_id,
                'company_name':company.company_name,
                'company_email':company.company_email,
                'hr_contact':company.hr_contact,
                'website':company.website,
                'company_status':company.company_status
            }
            data.append(d)
        return jsonify(data),200
    
    @app.route('/api/admin/drives/get',methods=['GET'])
    @jwt_required()
    def get_drives():
        if get_jwt().get('role')!='admin':
            return jsonify({'message':'Admin access required'}),403
        drives=PlacementDrive.query.all()
        data=[]
        for drive in drives:
            d = {
                'drive_id':drive.drive_id,
                'company':drive.company.company_name,
                'job_title':drive.job_title,
                'job_description':drive.job_description,
                'job_location':drive.job_location,
                'branch':drive.branch,
                'required_cgpa':drive.required_cgpa,
                'required_graduation_year':drive.required_graduation_year,
                'application_deadline':drive.application_deadline,
                'drive_status':drive.drive_status,
            }
            data.append(d)
        return jsonify(data),200
    
    
    @app.route('/api/admin/update/student/<int:s_id>',methods=['PUT'])
    @jwt_required()
    def update_student(s_id):
        if get_jwt().get('role')!='admin':
            return jsonify({'message':'Admin access required'}),403
        student = Student.query.filter_by(student_id=s_id).first()
        if not student:
            return jsonify({'message':'Student not found'}),404
        data=request.get_json()
        student.student_status='blacklisted'
        db.session.commit()
        return jsonify({'message':'Student status updated successfully'}),200
    
    @app.route('/api/admin/update/drive/<int:d_id>',methods=['PUT'])
    @jwt_required()
    def update_drive(d_id):
        if get_jwt().get('role')!='admin':
            return jsonify({'message':'Admin access required'}),403
        drive = PlacementDrive.query.get(d_id)
        if not drive:
            return jsonify({'message':'Placement Drive not found'}),404
        drive.drive_status='approved'
        db.session.commit()
        return jsonify({'message':'Placement Drive status updated successfully'}),200
    
    @app.route('/api/admin/search/student/<string:s_name>',methods=['GET'])
    @jwt_required()
    def search_student(s_name):
        if get_jwt().get('role')!='admin':
            return jsonify({'message':'Admin access required'}),403
        students=Student.query.filter(Student.student_name.like(f"%{s_name}%")).all()
        data=[]
        for student in students:
            d={
                'student_id':student.student_id,
                'student_name':student.student_name,
                'department':student.department,
                'cgpa':student.cgpa,
                'year_of_graduation':student.year_of_garduation,
                'student_status':student.student_status
            }
            data.append(d)
        return jsonify(data),200
    
    @app.route('/api/admin/search/company/<string:c_name>',methods=['GET'])
    @jwt_required()
    def search_company(c_name):
        if get_jwt().get('role')!='admin':
            return jsonify({'message':'Admin access required'}),403
        companies = Company.query.filter(Company.company_name.like(f"%{c_name}%")).all()
        data=[]
        for company in companies:
            d={
                'company_id':company.company_id,
                'company_name':company.company_name,
                'hr_contact':company.hr_contact,
                'website':company.website,
                'company_status':company.company_status
            }
            data.append(d)
        return jsonify(data),200
    
    @app.route('/api/admin/update/company_status/<int:c_id>/approve',methods=['PUT'])
    @jwt_required()
    def approve_company_status(c_id):
        if get_jwt().get('role')!='admin':
            return jsonify({'message':'Admin access required'}),403
        comp = Company.query.get(c_id)
        comp.company_status='approved'
        db.session.commit()
        return jsonify({'message':'Company Approved'}),200
    
    @app.route('/api/admin/update/company_status/<int:c_id>/blacklist',methods=['PUT'])
    @jwt_required()
    def blacklist_company(c_id):
        if get_jwt().get('role')!='admin':
            return jsonify({'message':'Admin access required'}),403
        comp = Company.query.get(c_id)
        comp.company_status='blacklisted'
        db.session.commit()
        return jsonify({'message':'Company Blacklisted'}),200