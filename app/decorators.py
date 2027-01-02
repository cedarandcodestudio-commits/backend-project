from functools import wraps

import jwt
from flask import current_app, g, jsonify, request


def require_auth(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        header = request.headers.get("Authorization")

        if header is None or not header.startswith("Bearer "):
            return jsonify({"error": "Missing or invalid token"}), 401
        token = header.removeprefix("Bearer ").strip()

        try:
            payload = jwt.decode(
                token,
                current_app.config["JWT_SECRET"],
                algorithms=["HS256"],
            )
        except jwt.InvalidTokenError:
            return jsonify({"error": "Missing or invalid token"}), 401

        g.user_id = int(payload["sub"])

        return f(*args, **kwargs)

    return wrapper