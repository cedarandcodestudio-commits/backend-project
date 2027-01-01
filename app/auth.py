import re
from flask import Blueprint, jsonify, request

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
    return jsonify({"error": "not implemented"}), 501