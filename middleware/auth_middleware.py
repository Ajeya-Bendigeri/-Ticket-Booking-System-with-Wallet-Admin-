import jwt
from flask import request, jsonify
from functools import wraps
from models.user_model import User

SECRET_KEY = "9f3c2b9a8e7d6c5f4a3b2c1d0e9f8a7b"


def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):

        token = None

        auth_header = request.headers.get("Authorization")

        if auth_header:
            token = auth_header.split(" ")[1]

        if not token:
            return jsonify({"error": "Token missing"}), 401

        try:
            data = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])

            current_user = User.objects(id=data["user_id"]).first()

            if not current_user:
                return jsonify({"error": "User not found"}), 401

        except Exception:
            return jsonify({"error": "Invalid token"}), 401

        return f(current_user, *args, **kwargs)

    return decorated