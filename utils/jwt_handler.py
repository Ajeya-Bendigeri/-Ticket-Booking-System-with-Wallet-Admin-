import jwt
import datetime

SECRET_KEY = "9f3c2b9a8e7d6c5f4a3b2c1d0e9f8a7b"

def generate_token(user_id):

    payload = {
        "user_id": str(user_id),
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=24)
    }

    token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")

    return token