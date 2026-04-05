from mongoengine import Document, ReferenceField, IntField, StringField, DateTimeField, fields
from datetime import datetime
from models.user_model import User


class Wallet_transaction(Document):

    user = fields.ReferenceField(
        User,
        required=True
    )

    amount = fields.IntField(
        required=True,
        min_value=1
    )

    transaction_type = fields.StringField(
        choices=[
            "credit",
            "debit",
            "refund"
        ],
        required=True
    )

    status = fields.StringField(
        choices=[
            "success",
            "failed"
        ],
        default="success"
    )

    reference_id = fields.StringField()

    description = fields.StringField()

    created_at = fields.DateTimeField(
        default=datetime.utcnow
    )

    updated_at = fields.DateTimeField(
        default=datetime.utcnow
    )
    meta = {
        "collection": "wallet_transactions",
        "indexes": [
            "user",
            "transaction_type",
            "reference_id"
        ]
    }