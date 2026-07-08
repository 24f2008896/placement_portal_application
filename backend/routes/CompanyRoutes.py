from models import *
from flask import jsonify, request
from datetime import datetime
from flask_jwt_extended import jwt_required,get_jwt,get_jwt_identity

def CompanyRoutes(app):
    @app.route('/api/company/profile',methods=['POST'])
    @jwt_required()
    def create_company_profile():
        if get_jwt().get('role')!='company':
            return jsonify({'message':'Company access required'}),403
        data = request.get_json()
        comp = Company.query.filter_by(company_name=data['name']).first()
        if comp :
            return jsonify({'message':'A company with this name already exists'}),400
        new_comp = Company(
            company_name = data['name'],
            hr_contact = data['contact'],
            website=data['website'],
            company_email=data['email']
        )
        db.session.add(new_comp)
        db.session.commit()
        comp_usr = User.query.filter_by(email=data['email']).first()
        comp_usr.profile_status='created'
        db.session.commit()
        return jsonify({'message':'Company registered successfully'}),200
    
    @app.route('/api/company/create/drives',methods=['POST'])
    @jwt_required()
    def create_drives():
        if get_jwt().get('role')!='company':
            return jsonify({'message':'Company access required'}),403
        c_email = get_jwt_identity()
        comp = Company.query.filter_by(company_email=c_email).first()
        if comp.company_status == 'not_approved' or comp.company_status=='blacklisted':
            return jsonify({'message':'Admin needs to approve company'}),400
        data = request.get_json()
        new_drive = PlacementDrive(
            company_id=comp.company_id,
            job_title=data['title'],
            job_description=data['descr'],
            job_location = data['loc'],
            branch = data['branch'],
            required_cgpa = data['cgpa'] if data['cgpa'] else 0.0,
            required_graduation_year = data['yog'],
            application_deadline = datetime.strptime(data['deadline'],'%Y-%m-%d').date(),
        )
        db.session.add(new_drive)
        db.session.commit()
        return jsonify({'message':'Drive created successfully'}),200
    
    @app.route('/api/company/get/drives',methods=['GET'])
    @jwt_required()
    def company_get_drives():
        if get_jwt().get('role')!='company':
            return jsonify({'message':'Company Access required'}),403
        c_email = get_jwt_identity()
        comp = Company.query.filter_by(company_email=c_email).first()
        if comp:
            if comp.company_status=='backlisted':
                return jsonify({'message':'Company Blacklisted'}),403
            approved_drives = [
            {
                "drive_id": drive.drive_id,
                "job_title": drive.job_title,
                "job_description": drive.job_description,
                "job_location": drive.job_location,
                "branch": drive.branch,
                "required_cgpa": drive.required_cgpa,
                "required_graduation_year": drive.required_graduation_year,
                'application_deadline': drive.application_deadline.strftime('%Y-%m-%d'),
                "drive_status": drive.drive_status
            } 
            for drive in comp.placement_drives 
            ]
            return jsonify(approved_drives), 200
        return jsonify({'message':'Company with this email not found'}),400
    
    