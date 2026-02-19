from flask import jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from models.user_model import User
from models import db

def signup_user(data):
    name = data.get("name")
    email = data.get("email")
    password = data.get("password")

    if not name or not email or not password:
        return jsonify({"error": "All fields are required"}), 400

    existing_user = User.query.filter_by(email=email).first()
    if existing_user:
        return jsonify({"error": "Email already exists"}), 400

    hashed_password = generate_password_hash(password)

    new_user = User(name=name, email=email, password=hashed_password)
    db.session.add(new_user)
    db.session.commit()

    return jsonify({"message": "User created successfully"}), 201


def login_user(data):
    email = data.get("email")
    password = data.get("password")

    # 🔥 Static admin login
    if email == "admin" and password == "admin123":
        return jsonify({
            "message": "Admin login successful",
            "role": "admin"
        }), 200

    # Normal user login
    user = User.query.filter_by(email=email).first()

    if not user or not check_password_hash(user.password, password):
        return jsonify({"error": "Invalid credentials"}), 401

    return jsonify({
        "message": "Login successful",
        "user_id": user.id,
        "role": "user"
    }), 200

