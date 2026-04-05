from mongoengine import BooleanField, DateTimeField, Document, IntField, StringField, ReferenceField
from models.event_model import Event
from datetime import datetime
from models.user_model import User


class Seat(Document):

    event = ReferenceField(
        Event,
        required=True
    )

    seat_number = StringField(required=True)

    price = IntField(
        required=True,
        min_value=1
    )
    reserved_by = ReferenceField(User)


    reserved_at = DateTimeField()


    status = StringField(
        choices=["AVAILABLE", "RESERVED", "BOOKED"],
        default="AVAILABLE"
    )
    created_at = DateTimeField(default=datetime.utcnow)

    is_booked = BooleanField(default=False)

    meta = {
        "collection": "seats",
        "indexes": [
            ("event", "seat_number")
        ]
    }