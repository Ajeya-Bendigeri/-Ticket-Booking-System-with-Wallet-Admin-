from flask import Blueprint, request
from services.auth_controller import signup_user, login_user

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")


@auth_bp.route("/signup", methods=["POST"])
def signup():
    """
    User Signup
    ---
    tags:
      - Authentication
    description: Register a new user
    parameters:
      - name: body
        in: body
        required: true
        schema:
          properties:
            email:
              type: string
              example: user@example.com
            password:
              type: string
              example: password123
    responses:
      201:
        description: User created successfully
      400:
        description: Invalid input or user already exists
    """

    data = request.get_json()
    response, status = signup_user(data)
    return response, status


@auth_bp.route("/login", methods=["POST"])
def login():
    """
    User Login
    ---
    tags:
      - Authentication
    description: Login user and return JWT token
    parameters:
      - name: body
        in: body
        required: true
        schema:
          properties:
            email:
              type: string
              example: user@example.com
            password:
              type: string
              example: password123
    responses:
      200:
        description: Login successful
      401:
        description: Invalid credentials
    """

    data = request.get_json()
    response, status = login_user(data)
    return response, status