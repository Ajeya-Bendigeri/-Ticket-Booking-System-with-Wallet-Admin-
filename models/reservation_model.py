from mongoengine import Document, StringField, ReferenceField, DateTimeField, ListField
from datetime import datetime, timedelta
from models.user_model import User
from models.seat_model import Seat


class Reservation(Document):

    user = ReferenceField(User, required=True)

    seats = ListField(
        ReferenceField(Seat),
        required=True
    )

    expires_at = DateTimeField(
        default=lambda: datetime.utcnow() + timedelta(minutes=5)
    )

    status = StringField(
        choices=["ACTIVE", "EXPIRED", "CONFIRMED"],
        default="ACTIVE"
    )

    created_at = DateTimeField(default=datetime.utcnow)

    meta = {
        "collection": "reservations",
        "indexes": ["expires_at"]
    }