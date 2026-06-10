from flask import Flask, jsonify, request
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import relationship
from sqlalchemy import text
from dotenv import load_dotenv
from werkzeug.security import generate_password_hash, check_password_hash

import uuid
import os

# Environemnt var
load_dotenv()
port = os.environ['PORT']
debug_mode = os.getenv("DEBUG") == "True"
db_uri = os.getenv("DATABASE_URL")
secret_key = os.getenv("SECRET_KEY")
track_modifications = os.getenv("TRACK_MODIFICATIONS")


app = Flask(__name__)

CORS(app)

app.config['SQLALCHEMY_DATABASE_URI'] = db_uri
app.config['SECRET_KEY'] = secret_key
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = track_modifications

db = SQLAlchemy(app)

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    
    passwords = relationship("Password", back_populates="user", lazy=True)

class Password(db.Model):
    __tablename__ = 'passwords'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(120), nullable=False)
    password = db.Column(db.String(200), nullable=False)
    website = db.Column(db.String(200), nullable=True)
    
    user_id = db.Column(db.String(36), db.ForeignKey('users.id'), nullable=False)
    
    user = relationship("User", back_populates="passwords")
    
with app.app_context():
    db.create_all()

@app.route("/health", methods=['GET'])
def health_check():
    db_status = "down"
    try:
        db.session.execute(text('SELECT 1'))
        db_status = "connected"
    except Exception as e:
        print(f"Health Check DB Error: {e}")
        db_status = "down"
        
    return jsonify({
        "backend": "running",
        "database": db_status
    }), 200

@app.route("/register", methods=['POST'])
def register():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")
    password_hash = generate_password_hash(password)

    existing_user = User.query.filter_by(email=email).first()
    if existing_user:
        return jsonify({"error": "User with this email already exists"}), 409

    try:
        new_user = User(email=email, password=password_hash)
        db.session.add(new_user)
        db.session.commit()
        return jsonify({"message": "Successfully created new user"}), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": "An internal error occurred"}), 500

@app.route("/login", methods=['POST'])
def login():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")
    
    user = User.query.filter_by(email=email).first()
    
    if user and check_password_hash(user.password, password):                 
        return jsonify({
            "message": "Successfully logged in!", 
            "uuid": user.id
        }), 200
    
    return jsonify({"error": "Invalid email or password"}), 401

@app.route("/addPassword", methods=['POST'])
def add_password():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")
    website = data.get("website")
    user_id = data.get("uuid")
    
    if username is None:
        return jsonify({"error": "username is null!"}), 422
    
    if password is None:
        return jsonify({"error": "password is null!"}), 422
    
    if user_id is None:
        return jsonify({"error": "user_id is null!"}), 422
    
    try:
        new_password = Password(username=username, password=password, website=website, user_id=user_id)
        db.session.add(new_password)
        db.session.commit()
        return jsonify({"message": f"Successfully created new password for user {user_id}"}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": "An internal error occurred"}), 500

@app.route("/removePassword", methods=['POST'])
def remove_password():
    data = request.get_json()

# getting one password for a specific user
@app.route("/getPassword", methods=['GET'])
def get_password():
    data = request.get_json()

# getting all passwords for a specific user
@app.route("/getPasswordList", methods=['GET'])
def get_password_list():
    data = request.get_json()
    user_id = data.get("uuid")
    
    passwords = Password.query.filter_by(user_id=user_id).all()
    
    password_list = [
        {
            "id": p.id,
            "username": p.username,
            "password": p.password,
            "website": p.website,
            "uuid": p.user_id,
        } for p in passwords
    ]
    
    return jsonify({"passwords": password_list})

app.run(host='0.0.0.0', port=port, debug=debug_mode)