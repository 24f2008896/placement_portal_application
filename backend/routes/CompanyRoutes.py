from models import *
from flask import jsonify, request
from flask_jwt_extended import jwt_required,get_jwt

def Company(app):
    return