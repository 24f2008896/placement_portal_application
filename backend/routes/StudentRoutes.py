from models import *
from flask import jsonify, request
from flask_jwt_extended import jwt_required,get_jwt

def StudentRoutes(app):
    @app.route('/api/student/profile',methods=['POST'])
    @jwt_required()
    def create_student_profile():
        if get_jwt().get('role')!='student':
            return jsonify({'message':'Student access required'}),400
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