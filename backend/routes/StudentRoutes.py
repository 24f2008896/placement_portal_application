from models import *
from flask import jsonify, request
from flask_jwt_extended import jwt_required,get_jwt,get_jwt_identity

def StudentRoutes(app):
    @app.route('/api/student/profile',methods=['POST'])
    @jwt_required()
    def create_student_profile():
        if get_jwt().get('role')!='student':
            return jsonify({'message':'Student access required'}),403
        data = request.get_json()
        stud = Student.query.filter_by(student_name=data['name']).first()
        if stud:
            return jsonify({'message':'A student with this name already exists'}),400
        new_stud = Student(
            student_name = data['name'],
            student_email = data['email'],
            department = data['dept'],
            cgpa = data['cgpa'],
            year_of_graduation = data['yog']
        )
        db.session.add(new_stud)
        db.session.commit()
        stud_user = User.query.filter_by(email=data['email']).first()
        stud_user.profile_status = 'created'
        db.session.commit()
        return jsonify({'message':'Student registered successfully'}),200
    
    @app.route('/api/student/get/drives',methods=['GET'])
    @jwt_required()
    def student_get_drives():
        if get_jwt().get('role')!='student':
            return jsonify({'message':'Student access required'}),403
        email = get_jwt_identity()
        stud = Student.query,filter_by(student_email=email).first()
        if stud.student_status == 'blacklisted':
            return jsonify({'message':'Student is blacklisted'}),403
        data = PlacementDrive.query.filter_by(drive_status='approved').all()
        serialized_data = []
        for drive in data:
            d = {
            'drive_id': drive.drive_id,
            'company': drive.company.company_name ,
            'job_title': drive.job_title,
            'job_description': drive.job_description,
            'job_location': drive.job_location,
            'branch': drive.branch,
            'required_cgpa': drive.required_cgpa,
            'required_graduation_year': drive.required_graduation_year,
            'application_deadline': drive.application_deadline.strftime('%Y-%m-%d')
            }
            serialized_data.append(d)
        return jsonify(serialized_data),200
    