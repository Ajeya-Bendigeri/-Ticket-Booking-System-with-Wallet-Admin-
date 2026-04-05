from models.user_model import User
from utils.password_utils import hash_password, verify_password
from utils.jwt_handler import generate_token


def signup_user(data):

    email = data.get("email")
    password = data.get("password")

    existing_user = User.objects(email=email).first()

    if existing_user:
        return {"error": "User already exists"}, 400

    hashed_password = hash_password(password)

    user = User(
        email=email,
        password=hashed_password
    )

    user.save()

    return {
        "message": "User created successfully"
    }, 201


def login_user(data):

    email = data.get("email")
    password = data.get("password")

    user = User.objects(email=email).first()

    if not user:
        return {"error": "Invalid credentials"}, 401

    if not verify_password(password, user.password):
        return {"error": "Invalid credentials"}, 401

    token = generate_token(user.id)

    return {
        "message": "Login successful",
        "token": token
    }, 200