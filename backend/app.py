from flask import Flask,jsonify,request
from flask_jwt_extended import JWTManager,jwt_required,get_jwt_identity,create_access_token
from flask_cors import CORS
from werkzeug.security import generate_password_hash, check_password_hash
from models import *
from routes.AdminRoutes import AdminRoutes
from routes.CompanyRoutes import CompanyRoutes
from routes.StudentRoutes import StudentRoutes

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///placement_portal.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY']='revathi_jwt_secret_key'
CORS(app)
jwt = JWTManager(app)
db.init_app(app)

@app.route('/api/register',methods=['POST'])
def register():
    data = request.get_json()
    user = User(username=data['username'],email=data['email'],password=generate_password_hash(data['password']),role=data['role'])
    if not User.query.filter_by(email=data['email']).first():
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
        access_token = create_access_token(identity=data['email'],additional_claims={'role':el.role,'profile':el.profile_status})
        return jsonify({'data':{'username':el.username,'email':el.email,'access_token':access_token},'message':'Login successful'})
    else:
        return jsonify({'message':'Incorrect email or password'}),401

AdminRoutes(app)
CompanyRoutes(app)
StudentRoutes(app)

if __name__=='__main__':
    with app.app_context():
        db.create_all()
        admin = User.query.filter_by(role='admin').first()
        if not admin:
            admin = User(username='admin',email='admin@gmail.com',password= generate_password_hash('123456'),role='admin',profile_status='created')
            db.session.add(admin)
            db.session.commit()
    app.run(debug=True)