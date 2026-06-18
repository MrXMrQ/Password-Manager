from flask import Flask, jsonify, request
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import relationship
from sqlalchemy import text
from dotenv import load_dotenv
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import timedelta

import uuid
import os

# Load environment variables
load_dotenv()
port = os.environ['PORT']
debug_mode = os.getenv("DEBUG") == "True"
db_uri = os.getenv("DATABASE_URL")
flask_secret_key = os.getenv("SECRET_FLASK_KEY")
jwt_secret_key = os.getenv("SECRET_JWT_KEY")
jwt_access_token_expiring_time = os.getenv("JWT_ACCESS_TOKEN_EXPIRING_TIME")
track_modifications = os.getenv("TRACK_MODIFICATIONS")

app = Flask(__name__)

def get_jwt_expiry(env_value: float | str) -> timedelta:
    value_str = str(env_value)
    
    if "." not in value_str:
        value_str += ".0"
        
    hours_str, minutes_str = value_str.split(".")
    
    if len(minutes_str) == 1:
        minutes_str += "0"
        
    hours = int(hours_str)
    minutes = int(minutes_str)
        
    return timedelta(hours=hours, minutes=minutes)

CORS(app)

app.config['SQLALCHEMY_DATABASE_URI'] = db_uri
app.config['SECRET_KEY'] = flask_secret_key
app.config['JWT_SECRET_KEY'] = jwt_secret_key
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = get_jwt_expiry(jwt_access_token_expiring_time)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = track_modifications

jwt = JWTManager(app)
db = SQLAlchemy(app)

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    
    passwords = relationship("Password", back_populates="user", lazy=True, cascade="all, delete-orphan")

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
        print(f"Health check: database error - {e}")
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
        print(f"Register: failed to create user - {e}")
        return jsonify({"error": "An internal error occurred"}), 500
    
@app.route("/delete-user", methods=['DELETE'])
@jwt_required()
def delete_user():
    user_id = get_jwt_identity()
    
    if not user_id:
        return jsonify({"error": "Invalid token"}), 401
    
    user = db.session.get(User, user_id)
    
    if not user:
        return jsonify({"error": "User not found"}), 404
        
    try:
        Password.query.filter_by(user_id=user_id).delete()
        db.session.delete(user)
        db.session.commit()
        return jsonify({"message": "User and all associated data successfully deleted!"}), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": "Failed to delete user. Please try again."}), 500

@app.route("/login", methods=['POST'])
def login():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")
    
    user = User.query.filter_by(email=email).first()
    
    if user and check_password_hash(user.password, password):
        access_token = create_access_token(identity=user.id)
                         
        return jsonify({
            "message": "Successfully logged in!", 
            "token": access_token
        }), 200
    
    return jsonify({"error": "Invalid email or password"}), 401

@app.route("/get-password-list", methods=['GET'])
@jwt_required()
def get_password_list():
    user_id = get_jwt_identity()
    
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

@app.route("/add-password", methods=['POST'])
@jwt_required()
def add_password():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")
    website = data.get("website")
    user_id = get_jwt_identity()
    
    if username is None:
        return jsonify({"error": "Username is required"}), 422
    
    if password is None:
        return jsonify({"error": "Password is required"}), 422
    
    try:
        new_password = Password(username=username, password=password, website=website, user_id=user_id)
        db.session.add(new_password)
        db.session.commit()
        return jsonify({"message": "Successfully created new password!"}), 201
    except Exception as e:
        db.session.rollback()
        print(f"Add password: failed to save entry - {e}")
        return jsonify({"error": "An internal error occurred"}), 500

@app.route("/upload-csv", methods=['POST'])
@jwt_required()
def upload_csv():
    """Upload multiple passwords from CSV with duplicate checking"""
    data = request.get_json()
    passwords_list = data.get("passwords", [])
    user_id = get_jwt_identity()
    
    if not passwords_list or not isinstance(passwords_list, list):
        return jsonify({"error": "passwords must be a non-empty array"}), 422
    
    successful_count = 0
    duplicate_count = 0
    failed_count = 0
    errors = []
    
    try:
        for idx, pwd_data in enumerate(passwords_list):
            try:
                username = pwd_data.get("username", "").strip()
                password = pwd_data.get("password", "").strip()
                website = pwd_data.get("website", "").strip() or None
                
                if not username or not password:
                    failed_count += 1
                    errors.append(f"Row {idx + 1}: username and password are required")
                    continue
                
                existing = Password.query.filter_by(
                    user_id=user_id,
                    username=username,
                    password=password,
                    website=website
                ).first()
                
                if existing:
                    duplicate_count += 1
                    continue
                
                # Add new password
                new_password = Password(
                    username=username, 
                    password=password, 
                    website=website, 
                    user_id=user_id
                )
                db.session.add(new_password)
                successful_count += 1
                
            except Exception as e:
                failed_count += 1
                errors.append(f"Row {idx + 1}: {str(e)}")
                continue
        
        db.session.commit()
        
        return jsonify({
            "message": f"CSV upload completed: {successful_count} added, {duplicate_count} duplicates",
            "added": successful_count,
            "duplicates": duplicate_count,
            "failed": failed_count,
            "total": len(passwords_list),
            "errors": errors if errors else None
        }), 201 if successful_count > 0 else 400
        
    except Exception as e:
        db.session.rollback()
        print(f"CSV upload: unexpected error - {e}")
        return jsonify({
            "error": "CSV upload failed",
            "added": successful_count,
            "duplicates": duplicate_count,
            "failed": failed_count
        }), 500

@app.route("/remove-password", methods=['DELETE'])
@jwt_required()
def remove_password():
    data = request.get_json()
    password_id = data.get("id")
    
    if password_id is None:
        return jsonify({"error": "Password ID is required"}), 422
    
    user_id = get_jwt_identity()
    
    password_entry = Password.query.filter_by(id=password_id, user_id=user_id).first()
    
    if not password_entry:
        return jsonify({"error": "Password entry not found or unauthorized"}), 404
    
    try:
        db.session.delete(password_entry)
        db.session.commit()
        return jsonify({"message": f"Successfully deleted password with ID {password_id}"}), 200
    except Exception as e:
        db.session.rollback()
        print(f"Remove password: failed to delete entry {password_id} - {e}")
        return jsonify({"error": "An internal error occurred"}), 500
    
@app.route("/edit-password", methods=['PATCH'])
@jwt_required()
def edit_password():
    data = request.get_json()
    password_id = data.get("id")
    
    user_id = get_jwt_identity()
    
    if password_id is None:
        return jsonify({"error": "Password ID is required"}), 422
    
    password_entry = Password.query.filter_by(id=password_id, user_id=user_id).first()
    
    if not password_entry:
        return jsonify({"error": "Password entry not found or unauthorized"}), 404
    
    if "username" in data:
        password_entry.username = data.get("username")
        
    if "password" in data:
        password_entry.password = data.get("password")
        
    if "website" in data:
        password_entry.website = data.get("website")
        
    try:
        db.session.commit()
        return jsonify({"message": f"Password with ID {password_id} successfully updated!"}), 200
    except Exception as e:
        db.session.rollback()
        print(f"Edit password: failed to update entry {password_id} - {e}")
        return jsonify({"error": "An internal error occurred"}), 500

app.run(host='0.0.0.0', port=port, debug=debug_mode)