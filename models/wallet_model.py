from mongoengine import Document, IntField, ReferenceField, DateTimeField, fields, StringField
from datetime import datetime
from models.user_model import User


class Wallet(Document):

    user = fields.ReferenceField(
        User,
        required=True,
        unique=True
    )

    balance = fields.IntField(
        default=0,
        min_value=0
    )

    created_at = fields.DateTimeField(
        default=datetime.utcnow
    )

    updated_at = fields.DateTimeField(
        default=datetime.utcnow
    )

    meta = {
        "collection": "wallets",
        "indexes": [
            "user"
        ]
    }