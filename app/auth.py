import re
from datetime import datetime, timedelta, timezone

import jwt
from flask import Blueprint, current_app, g, jsonify, request
from sqlalchemy.exc import IntegrityError
from werkzeug.security import check_password_hash, generate_password_hash

from app.decorators import require_auth
from app.extensions import db
from app.models import User

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["POST"])
def register():
    # Read the body. Missing or broken JSON becomes None instead of crashing.
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "request body must be a JSON object"}), 400

    email = data.get("email")
    if not isinstance(email, str):
        return jsonify({"error": "email is required and must be text"}), 400
    
    email = email.strip().lower()
    if not email:
        return jsonify({"error": "email cannot be empty"}), 400
    if len(email) > 255:
        return jsonify({"error": "email must be 255 characters or fewer"}), 400
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        return jsonify({"error": "email must look like name@example.com"}), 400

    password = data.get("password")
    if not isinstance(password, str):
        return jsonify({"error": "password is required and must be text"}), 400

    if not password.strip():
        return jsonify({"error": "password cannot be only spaces"}), 400
    if len(password) < 8:
        return jsonify({"error": "password must be at least 8 characters"}), 400
    if len(password) > 128:
        return jsonify({"error": "password must be 128 characters or fewer"}), 400
    
    # Is this email already registered?
    existing = db.session.scalar(db.select(User).filter_by(email=email))
    if existing:
        return jsonify({"error": "email is already registered"}), 409

    # Store a hash, never the real password
    hashed = generate_password_hash(password)
    new_user = User(email=email, password_hash=hashed)

    db.session.add(new_user)
    try:
        db.session.commit()
    except IntegrityError:
        # Someone else registered this email a moment earlier
        db.session.rollback()
        return jsonify({"error": "email is already registered"}), 409

    return jsonify({"id": new_user.id, "email": new_user.email}), 201

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"error": "Email and password are required"}), 400

    user = User.query.filter_by(email=email).first()

    if user is None or not check_password_hash(user.password_hash, password):
        return jsonify({"error": "Invalid email or password"}), 401

    payload = {
        "sub": str(user.id),
        "role": "user",
        "exp": datetime.now(timezone.utc)
        + timedelta(minutes=current_app.config["JWT_LIFETIME_MINUTES"]),
    }

    token = jwt.encode(payload, current_app.config["JWT_SECRET"], algorithm="HS256")
    return jsonify({"access_token": token}), 200

@auth_bp.get("/me")
@require_auth
def me():
    user = db.session.get(User, g.user_id)
    if user is None:
        return jsonify({"error": "Missing or invalid token"}), 401
    return jsonify({"id": user.id, "email": user.email}), 200