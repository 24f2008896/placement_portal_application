from flask import Flask,jsonify,request
from flask_jwt_extended import JWTManager,jwt_required,get_jwt_identity,create_access_token,get_jwt
from flask_cors import CORS
from werkzeug.security import generate_password_hash, check_password_hash
from models import *
from datetime import date, datetime
from sqlalchemy import or_
from flask_caching import Cache

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///placement_portal.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY']='revathi_jwt_secret_key'
app.config['CACHE_TYPE'] = 'RedisCache'
app.config['CACHE_REDIS_URL'] = 'redis://localhost:6379/0'

CORS(app)
jwt = JWTManager(app)
cache = Cache(app)
db.init_app(app)

# -------------------- Register and Login Routes -----------------------
@app.route('/api/register',methods=['POST'])
def register():
    data = request.get_json()
    if not User.query.filter_by(email=data['email']).first():
        user = User(username=data['username'],email=data['email'],password=generate_password_hash(data['password']),role=data['role'])
        db.session.add(user)
        db.session.commit()
        return jsonify({'message':f"Registration successfull for {user.role}"}),200
    else:
        return jsonify({'message':'User with this email already exists'}),400
    
@app.route('/api/login',methods=['POST'])
def login():
    data = request.get_json()
    el = User.query.filter_by(email=data['email']).first()
    if el and check_password_hash(el.password,data['password']):
        if el.role!=data['role']:
            return jsonify({'message':'Incorrect user role'}),400
        access_token = create_access_token(identity=data['email'],additional_claims={'role':el.role,'profile':el.profile_status})
        return jsonify({'data':{'username':el.username,'email':el.email,'access_token':access_token},'message':'Login successful'}),200
    else:
        return jsonify({'message':'Incorrect email or password'}),400

# -------------------- Admin Routes -----------------------
@app.route('/api/admin/students/get',methods=['GET'])
@jwt_required()
@cache.cached(timeout=60,key_prefix='get_students')
def get_students():
    if get_jwt().get('role')!='admin':
        return jsonify({'message':'Admin access required'}),400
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
            'skills':student.skills,
            'student_status':student.student_status
        }
        data.append(d)
    return jsonify(data),200

@app.route('/api/admin/companies/get',methods=['GET'])
@jwt_required()
@cache.cached(timeout=60,key_prefix='get_companies')
def get_companies():
    if get_jwt().get('role')!='admin':
        return jsonify({'message':'Admin access required'}),400
    companies = Company.query.all()
    data=[]
    for company in companies:
        d={
            'company_id':company.company_id,
            'company_name':company.company_name,
            'company_industry':company.company_industry,
            'company_location':company.company_location,
            'company_email':company.company_email,
            'hr_contact':company.hr_contact,
            'website':company.website,
            'company_status':company.company_status
        }
        data.append(d)
    return jsonify(data),200

@app.route('/api/admin/drives/get',methods=['GET'])
@jwt_required()
@cache.cached(timeout=60,key_prefix='get_drives')
def get_drives():
    if get_jwt().get('role')!='admin':
        return jsonify({'message':'Admin access required'}),400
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
            'salary':drive.salary,
            'required_skills':drive.required_skills,
            'required_cgpa':drive.required_cgpa,
            'required_graduation_year':drive.required_graduation_year,
            'application_deadline':(drive.application_deadline).strftime("%Y-%m-%d"),
            'drive_status':drive.drive_status,
            'company_status':drive.company.company_status
        }
        data.append(d)
    return jsonify(data),200

@app.route('/api/admin/applications/get',methods=['GET'])
@jwt_required()
@cache.cached(timeout=60,key_prefix='get_applications')
def get_applications():
    if get_jwt().get('role')!='admin':
        return jsonify({'message':'Admin access required'}),400
    applications = Application.query.all()
    data=[]
    for appl in applications:
        drive = PlacementDrive.query.get(appl.drive_id)
        d={
            'application_id': appl.application_id,
            'student_name':appl.student.student_name,
            'company_name': drive.company.company_name,
            'position':drive.job_title,
            'application_date':(appl.application_date).strftime('%Y-%m-%d'),
            'application_status':appl.application_status,
            'feedback':appl.feedback
        }
        data.append(d)
    return jsonify(data),200


@app.route('/api/admin/update/student/<int:s_id>/<string:a>',methods=['PUT'])
@jwt_required()
def update_student(s_id,a):
    if get_jwt().get('role')!='admin':
        return jsonify({'message':'Admin access required'}),400
    student = Student.query.filter_by(student_id=s_id).first()
    if not student:
        return jsonify({'message':'Student not found'}),400
    student.student_status=a
    user = User.query.filter_by(email=student.student_email).first()
    user.profile_status=a
    db.session.commit()
    cache.delete('get_students')
    cache.delete_memoized(company_view_student_profile,s_id)
    return jsonify({'message':'Student status updated successfully'}),200

@app.route('/api/admin/update/drive/<int:d_id>/<string:a>',methods=['PUT'])
@jwt_required()
def update_drive(d_id,a):
    if get_jwt().get('role')!='admin':
        return jsonify({'message':'Admin access required'}),400
    drive = PlacementDrive.query.get(d_id)
    if not drive:
        return jsonify({'message':'Placement Drive not found'}),400
    drive.drive_status=a
    db.session.commit()
    cache.delete('get_drives')
    cache.delete_memoized(student_get_drives)
    cache.delete_memoized(company_get_drives)
    return jsonify({'message':'Placement Drive status updated successfully'}),200

@app.route('/api/admin/update/company/<int:c_id>/<string:a>',methods=['PUT'])
@jwt_required()
def update_company_status(c_id,a):
    if get_jwt().get('role')!='admin':
        return jsonify({'message':'Admin access required'}),400
    comp = Company.query.get(c_id)
    comp.company_status=a
    user = User.query.filter_by(email=comp.company_email).first()
    user.profile_status=a
    db.session.commit()
    cache.delete('get_companies')
    cache.delete('get_drives')
    cache.delete_memoized(student_get_drives)
    return jsonify({'message':'Company Status Updated'}),200

@app.route('/api/admin/search/student/<string:s>',methods=['GET'])
@jwt_required()
@cache.memoize(timeout=60)
def search_student(s):
    if get_jwt().get('role')!='admin':
        return jsonify({'message':'Admin access required'}),400
    query=[
        Student.student_name.ilike(f"%{s}%"),
        Student.student_email.ilike(f"%{s}%")
    ]
    if s.isdigit():
        query.append(Student.student_id==int(s))
    students=Student.query.filter(or_(*query)).all()
    data=[]
    for student in students:
        d={
            'student_id':student.student_id,
            'student_name':student.student_name,
            'student_email':student.student_email,
            'department':student.department,
            'cgpa':student.cgpa,
            'year_of_graduation':student.year_of_graduation,
            'skills':student.skills,
            'student_status':student.student_status
        }
        data.append(d)
    return jsonify(data),200

@app.route('/api/admin/search/company/<string:c_name>',methods=['GET'])
@jwt_required()
@cache.memoize(timeout=60)
def search_company(c_name):
    if get_jwt().get('role')!='admin':
        return jsonify({'message':'Admin access required'}),400
    query = [
        Company.company_name.ilike(f"%{c_name}%"),
        Company.company_industry.ilike(f"%{c_name}%")
    ]
    companies = Company.query.filter(or_(*query)).all()
    data=[]
    for company in companies:
        d={
            'company_id':company.company_id,
            'company_name':company.company_name,
            'company_email':company.company_email,
            'company_industry':company.company_industry,
            'company_location':company.company_location,
            'hr_contact':company.hr_contact,
            'website':company.website,
            'company_status':company.company_status
        }
        data.append(d)
    return jsonify(data),200

@app.route('/api/admin/summary', methods=['GET'])
@jwt_required()
def admin_summary():
    if get_jwt().get('role') != 'admin':
        return jsonify({'message': 'Admin access required'}), 400
    drives = PlacementDrive.query.all()
    placement_summary = {}
    for drive in drives:
        company_name = drive.company.company_name
        if company_name not in placement_summary:
            placement_summary[company_name] = {
                'total_applications': 0,
                'total_placements': 0
            }
        applications = Application.query.filter_by(drive_id=drive.drive_id).all()
        placement_summary[company_name]['total_applications'] += len(applications)
        for application in applications:
            placements_count = Placement.query.filter_by(application_id=application.application_id).count()
            placement_summary[company_name]['total_placements'] += placements_count
    company_names=[]
    company_applications=[]
    company_placements=[]
    for name,summary in placement_summary.items():
        company_names.append(name)
        company_applications.append(summary['total_applications'])
        company_placements.append(summary['total_placements'])
    approved_drives = sum(1 for drive in drives if drive.drive_status=='approved')
    students = Student.query.filter_by(student_status='active').all()
    active_students = sum(1 for student in students)
    companies = Company.query.all()
    active_comapnies = sum(1 for company in companies if company.company_status=='approved')
    total_placements=len(Placement.query.all())
    return jsonify({
        'company_names':company_names,
        'company_applications':company_applications,
        'company_placements':company_placements,
        'active_students':active_students,
        'active_companies':active_comapnies,
        'active_drives':approved_drives,
        'total_placements': total_placements
    }),200

    

# -------------------- Company Routes -----------------------
@app.route('/api/company/profile',methods=['POST'])
@jwt_required()
def create_company_profile():
    if get_jwt().get('role')!='company':
        return jsonify({'message':'Company access required'}),400
    data = request.get_json()
    comp = Company.query.filter_by(company_name=data['name']).first()
    if comp :
        return jsonify({'message':'A company with this name already exists'}),400
    comp = Company.query.filter_by(company_name=data['name']).first()
    comp = Company.query.filter_by(company_name=data['name']).first()
    comp = Company.query.filter_by(company_name=data['name']).first()
    new_comp = Company(
        company_name = data['name'],
        company_industry=data['industry'],
        company_location=data['location'],
        hr_contact = data['contact'],
        website=data['website'],
        company_email=data['email']
    )
    db.session.add(new_comp)
    db.session.commit()
    comp_usr = User.query.filter_by(email=data['email']).first()
    comp_usr.profile_status='created'
    db.session.commit()
    cache.delete('get_companies')
    return jsonify({'message':'Company registered successfully'}),200

@app.route('/api/company/create/drives',methods=['POST'])
@jwt_required()
def create_drives():
    if get_jwt().get('role')!='company':
        return jsonify({'message':'Company access required'}),400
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
        salary=data['salary'],
        required_skills= data['skills'],
        required_cgpa = data['cgpa'] if data['cgpa'] else 0.0,
        required_graduation_year = data['yog'],
        application_deadline = datetime.strptime(data['deadline'],'%Y-%m-%d').date(),
    )
    if  datetime.strptime(data['deadline'],'%Y-%m-%d').date() < date.today():
        return jsonify({'message':'Do not select past dates'}),400
    db.session.add(new_drive)
    db.session.commit()
    cache.delete_memoized(company_get_drives)
    cache.delete('get_drives')
    cache.delete_memoized(student_get_drives)
    return jsonify({'message':'Drive created successfully'}),200

@app.route('/api/company/get/drives',methods=['GET'])
@jwt_required()
@cache.memoize(timeout=60)
def company_get_drives():
    if get_jwt().get('role')!='company':
        return jsonify({'message':'Company Access required'}),400
    c_email = get_jwt_identity()
    comp = Company.query.filter_by(company_email=c_email).first()
    if comp:
        if comp.company_status=='backlisted':
            return jsonify({'message':'Company Blacklisted'}),400
        approved_drives = [
        {
            "drive_id": drive.drive_id,
            "job_title": drive.job_title,
            "job_description": drive.job_description,
            "job_location": drive.job_location,
            "branch": drive.branch,
            "salary":drive.salary,
            "required_skills":drive.required_skills,
            "required_cgpa": drive.required_cgpa,
            "required_graduation_year": drive.required_graduation_year,
            'application_deadline': drive.application_deadline.strftime('%Y-%m-%d'),
            "drive_status": drive.drive_status
        } 
        for drive in comp.placement_drives 
        ]
        return jsonify(approved_drives), 200
    return jsonify({'message':'Company with this email not found'}),400

@app.route('/api/company/get/applications',methods=['GET'])
@jwt_required()
@cache.memoize(timeout=60)
def company_get_applications():
    if get_jwt().get('role')!='company':
        return jsonify({'message':'Company Access required'}),400
    email = get_jwt_identity()
    c_id = Company.query.filter_by(company_email=email).first().company_id
    drives = PlacementDrive.query.filter_by(company_id=c_id).all()
    data=[]
    for drive in drives:
        applications = Application.query.filter_by(drive_id=drive.drive_id,application_status='applied').all()
        for appl in applications:
            if appl.student.student_status=='active':
                d={
                    'application_id': appl.application_id,
                    'student_id':appl.student_id,
                    'student_name':appl.student.student_name,
                    'application_date':appl.application_date.strftime('%Y-%m-%d'),
                    'application_status':appl.application_status,
                    'feedback':appl.feedback
                }
                data.append(d)
    return jsonify(data),200

@app.route('/api/company/get/interviews',methods=['GET'])
@jwt_required()
@cache.memoize(timeout=60)
def company_get_interviews():
    if get_jwt().get('role')!='company':
        return jsonify({'message':'Company Access required'}),400
    email = get_jwt_identity()
    c_id = Company.query.filter_by(company_email=email).first().company_id
    drives = PlacementDrive.query.filter_by(company_id=c_id).all()
    data=[]
    for drive in drives:
        applications = Application.query.filter(
    Application.drive_id == drive.drive_id,
    Application.application_status.in_(['shortlisted', 'scheduled'])
).all()

        for appl in applications:
            if Student.query.get(appl.student_id).student_status=='active':
                d={
                    'application_id': appl.application_id,
                    'student_name':appl.student.student_name,
                    'application_date':appl.application_date.strftime('%Y-%m-%d'),
                    'application_status':appl.application_status,
                    'feedback':appl.feedback,
                    'student_email':appl.student.student_email
                }
                data.append(d)
    return jsonify(data),200

@app.route('/api/company/update/application/<int:a_id>/<string:s>', methods=['PUT'])
@jwt_required()
def update_application(a_id, s):
    if get_jwt().get('role') != 'company':
        return jsonify({'message': 'Company access required'}), 400
    application = Application.query.get(a_id)
    drive = PlacementDrive.query.get(application.drive_id)
    data = request.get_json()
    application.application_status = s
    if s == 'shortlisted':
        application.feedback = 'Student has been shortlisted'      
    elif s == 'scheduled':
        application.feedback = 'Interview Phase'
    elif s == 'rejected':
        feedback_val = data.get('feedback') or data.get('txtfeedback') or 'No feedback provided'
        application.feedback = f"Rejected, Application Feedback: {feedback_val}"
        
    elif s == 'selected':
        if 'joining_date' not in data:
            return jsonify({'message': 'Joining date is required for selection'}), 400 
        try:
            parsed_date = datetime.strptime(data['joining_date'], '%Y-%m-%d').date()
        except ValueError:
            return jsonify({'message': 'Invalid date format. Use YYYY-MM-DD'}), 400
            
        if parsed_date < date.today():
            return jsonify({'message': 'Joining date cannot be in the past'}), 400
            
        p = Placement(
            drive_id=application.drive_id,
            application_id=a_id,
            position=drive.job_title,
            salary=drive.salary,
            joining_date=parsed_date
        )
        application.feedback = 'student has been selected'
        db.session.add(p)

    # Commit all state updates safely
    db.session.commit()

    # 2. Build email payload
    from tasks import send_status_update_email
    student_obj = Student.query.get(application.student_id)
    
    email_payload = {
        'student_name': student_obj.student_name,
        'company_name': drive.company.company_name,
        'job_title': drive.job_title,
        'feedback': application.feedback,
        'status': application.application_status,
        'student_email': student_obj.student_email
    }
    
    if s == 'selected':
        email_payload['joining_date'] = parsed_date.strftime("%Y-%m-%d")

    send_status_update_email(email_payload)
    cache.delete_memoized(company_get_applications)
    cache.delete_memoized(company_get_interviews)
    cache.delete_memoized(student_get_applications)
    cache.delete('get_applications')
    
    return jsonify({'message': 'Application Status updated successfully'}), 200

@app.route('/api/company/interview/<string:email>/<int:a_id>',methods=['POST'])
@jwt_required()
def interview(email,a_id):
    if get_jwt().get('role')!='company':
        return jsonify({'message':'Company Access Required'}),400
    application = Application.query.get(a_id)
    student=Student.query.get(application.student_id)
    drive = PlacementDrive.query.get(application.drive_id)
    data = request.get_json()
    time = data['time'].replace('T',' ')
    if datetime.strptime(time,'%Y-%m-%d %H:%M')<datetime.now():
        return jsonify({'message':'The interview cannot be in the past!'}),400
    from tasks import send_interview_mail
    data={
        'student_email':email,
        'company_name': drive.company.company_name,
        'job_title':drive.job_title,
        'student_name':student.student_name,
        'datetime':time.split(' ')
    }
    send_interview_mail(data)
    update_application(a_id,'scheduled')
    cache.delete('get_applications')
    cache.delete_memoized(company_get_applications)
    cache.delete_memoized(company_get_interviews)
    cache.delete_memoized(student_get_applications)
    return jsonify({'message':'Interview Scheduled successfully'}),200

@app.route('/api/company/view/<int:id>',methods=['GET'])
@jwt_required()
@cache.memoize(timeout=60)
def company_view_student_profile(id):
    if get_jwt().get('role')!='company':
        return jsonify({'message':'Company access required'}),400
    stud = Student.query.get(id)
    
    data={
        'student_id':stud.student_id,
        'student_name':stud.student_name,
        'student_email':stud.student_email,
        'department':stud.department,
        'cgpa':stud.cgpa,
        'yog':stud.year_of_graduation,
        'skills':stud.skills,
    }
    return jsonify(data),200

# -------------------- Student Routes -----------------------
@app.route('/api/student/profile',methods=['POST'])
@jwt_required()
def create_student_profile():
    if get_jwt().get('role')!='student':
        return jsonify({'message':'Student access required'}),400
    data = request.get_json()
    new_stud = Student(
        student_name = data['name'],
        student_email = data['email'],
        department = data['dept'],
        cgpa = data['cgpa'],
        year_of_graduation = data['yog'],
        skills=data['skills'],
    )
    db.session.add(new_stud)
    db.session.commit()
    stud_user = User.query.filter_by(email=data['email']).first()
    stud_user.profile_status = 'created'
    db.session.commit()
    cache.delete('get_students')
    return jsonify({'message':'Student registered successfully'}),200

@app.route('/api/student/view/<string:email>',methods=['GET'])
@jwt_required()
@cache.memoize(timeout=60)
def view_student_profile(email):
    if get_jwt().get('role')!='student':
        return jsonify({'message':'Student access required'}),400
    stud = Student.query.filter_by(student_email=email).first()
    if stud:
        data={
            'student_id':stud.student_id,
            'student_name':stud.student_name,
            'student_email':stud.student_email,
            'department':stud.department,
            'cgpa':stud.cgpa,
            'yog':stud.year_of_graduation,
            'skills':stud.skills,
        }
        return jsonify(data),200
    else:
        return jsonify({'message':'Student with this email not found'}),400
    

@app.route('/api/student/update/<string:email>',methods=['PUT'])
@jwt_required()
def update_student_profile(email):
    if get_jwt().get('role')!='student':
        return jsonify({'message':'Student access required'}),400
    data = request.get_json()
    stud = Student.query.filter_by(student_email = email).first()
    stud.department = data.get('dept') if data.get('dept') not in [None,''] else stud.department
    stud.cgpa = float(data.get('cgpa')) if data.get('cgpa') not in [None,''] else stud.cgpa
    stud.year_of_graduation = int(data.get('yog')) if data.get('yog') not in [None,''] else stud.year_of_graduation
    stud.skills = data.get('skills') if data.get('skills') not in [None,''] else stud.skills
    db.session.commit()
    cache.delete_memoized(view_student_profile,email)
    return jsonify({'message':'Profile Updated successfully'}),200

@app.route('/api/student/get/drives',methods=['GET'])
@jwt_required()
@cache.memoize(timeout=60)
def student_get_drives():
    if get_jwt().get('role')!='student':
        return jsonify({'message':'Student access required'}),400
    data = PlacementDrive.query.filter_by(drive_status='approved').all()
    serialized_data = []
    for drive in data:
        if drive.company.company_status=='approved':
          d = {
              'drive_id': drive.drive_id,
              'company': drive.company.company_name,
              'job_title': drive.job_title,
              'job_description': drive.job_description,
              'job_location': drive.job_location,
              'branch': drive.branch,
              'salary':drive.salary,
              'required_skills':drive.required_skills,
              'required_cgpa': drive.required_cgpa,
              'required_graduation_year': drive.required_graduation_year,
              'application_deadline': drive.application_deadline.strftime('%Y-%m-%d'),
              'drive_status':drive.drive_status,
          }
          serialized_data.append(d)
    return jsonify(serialized_data), 200

@app.route('/api/student/search/drive/<string:c>',methods=['GET'])
@jwt_required()
@cache.memoize(timeout=60)
def search_drive(c):
    if get_jwt().get('role')!='student':
        return jsonify({'message':'Student access required'}),400
    all_drives = (
        PlacementDrive.query
        .join(Company)
        .filter(
            or_(
                PlacementDrive.job_title.ilike(f"%{c}%"),
                Company.company_name.ilike(f"%{c}%"),
                PlacementDrive.required_skills.ilike(f"%{c}%")
            )
        )
        .all()
    )
    drives = [drive for drive in all_drives if drive.drive_status=='approved']
    data=[]
    for drive in drives:
        d = {
            'drive_id':drive.drive_id,
            'company':drive.company.company_name,
            'job_title':drive.job_title,
            'job_description':drive.job_description,
            'job_location':drive.job_location,
            'branch':drive.branch,
            'salary':drive.salary,
            'required_skills':drive.required_skills,
            'required_cgpa':drive.required_cgpa,
            'required_graduation_year':drive.required_graduation_year,
            'application_deadline':drive.application_deadline,
            'drive_status':drive.drive_status,
        }
        data.append(d)
    return jsonify(data),200

@app.route('/api/student/apply/<int:d_id>/<string:email>',methods=['POST'])
@jwt_required()
def apply_drive(d_id,email):
    if get_jwt().get('role')!='student':
        return jsonify({'message':'Student access required'}),400
    student = Student.query.filter_by(student_email=email).first() 
    drive = PlacementDrive.query.get(d_id)
    s_id = student.student_id
    application = Application.query.filter_by(student_id=s_id,drive_id=d_id).first()
    if application:
        return jsonify({'message':'You have already applied to a post in this drive'}),400
    req_skills_raw = drive.required_skills.replace(',', ' ').lower().split()
    required_skills_set = set(req_skills_raw)
    stud_skills_raw = student.skills.replace(',', ' ').lower().split()
    student_skills_set = set(stud_skills_raw)
    if required_skills_set.issubset(student_skills_set) and student.cgpa >= drive.required_cgpa and student.year_of_graduation == drive.required_graduation_year:
      appl = Application(
          student_id=s_id,
          drive_id=d_id,
          application_date = date.today(),
          feedback='Student applied to this position'
      )
      db.session.add(appl)
      db.session.commit()
      cache.delete_memoized(student_get_applications)
      cache.delete('get_applications')
      cache.delete_memoized(company_get_applications)
      return jsonify({'message':'Application sent successfully'}),200
    return jsonify({'message':'You are not eligible for this role'}),400

@app.route('/api/student/get/applications',methods=['GET'])
@jwt_required()
@cache.memoize(timeout=60)
def student_get_applications():
    if get_jwt().get('role')!='student':
        return jsonify({'message':'Student access required'}),400
    email = get_jwt_identity()
    s_id = Student.query.filter_by(student_email=email).first().student_id
    applications = Application.query.filter_by(student_id=s_id).all()
    data=[]
    for appl in applications:
        d={
            'application_id': appl.application_id,
            'company_name':PlacementDrive.query.get(appl.drive_id).company.company_name,
            'position':PlacementDrive.query.get(appl.drive_id).job_title,
            'application_date':(appl.application_date).strftime('%Y-%m-%d'),
            'application_status':appl.application_status,
            'feedback':appl.feedback
        }
        data.append(d)
    return jsonify(data),200

@app.route('/api/student/export/application',methods=['POST'])
@jwt_required()
def export():
    if get_jwt().get('role')!='student':
        return jsonify({'message':'Student access required'}),400
    from tasks import export_csv_application
    email = get_jwt_identity()
    export_csv_application(email)
    return jsonify({'message':'Applications report is getting generated and will be sent out to you in a while'}),200

if __name__=='__main__':
    with app.app_context():
        db.create_all()
        admin = User.query.filter_by(role='admin').first()
        if not admin:
            admin = User(username='admin',email='admin@gmail.com',password= generate_password_hash('123456'),role='admin',profile_status='created')
            db.session.add(admin)
            db.session.commit()
    app.run(debug=True)