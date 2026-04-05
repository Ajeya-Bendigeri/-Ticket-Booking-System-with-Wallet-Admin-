from mongoengine import Document, ReferenceField, ListField, IntField, StringField, DateTimeField
from datetime import datetime
from models.user_model import User
from models.seat_model import Seat
from models.event_model import Event


class Booking(Document):

    user = ReferenceField(User, required=True)

    event = ReferenceField(Event, required=True)

    seats = ListField(
        ReferenceField(Seat),
        required=True
    )

    total_amount = IntField(
        required=True,
        min_value=1
    )

    payment_status = StringField(
        choices=["PAID", "REFUNDED"],
        default="PAID"
    )

    booking_status = StringField(
        choices=["CONFIRMED", "CANCELLED"],
        default="CONFIRMED"
    )

    created_at = DateTimeField(default=datetime.utcnow)

    meta = {
        "collection": "bookings",
        "indexes": ["user"]
    }