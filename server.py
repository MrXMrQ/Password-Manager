from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import relationship
from sqlalchemy import text

import uuid

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///passwords.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    
    passwords = relationship("Passwords", back_populates="user", lazy=True)

class Passwords(db.Model):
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

    existing_user = User.query.filter_by(email=email).first()
    if existing_user:
        return jsonify({"error": "User with this email already exists"}), 409

    try:
        new_user = User(email=email, password=password)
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
    
    if user and user.password == password:
        return jsonify({
            "message": "Successfully logged in!", 
            "uuid": user.id
        }), 200
    
    return jsonify({"error": "Invalid email or password"}), 401

app.run(port=5000)