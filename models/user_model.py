from mongoengine import Document, StringField, DateTimeField
from datetime import datetime


class User(Document):

    email = StringField(
        required=True,
        unique=True,
        regex=r"^[\w\.-]+@[\w\.-]+\.\w+$"
    )

    password = StringField(
        required=True,
        min_length=6
    )

    role = StringField(
        choices=["user", "admin"],
        default="user"
    )

    created_at = DateTimeField(default=datetime.utcnow)

    meta = {
        "collection": "users",
        "indexes": ["email"]
    }