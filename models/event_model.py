from mongoengine import Document, StringField, DateTimeField, IntField
from datetime import datetime


class Event(Document):

    name = StringField(required=True)

    description = StringField()

    location = StringField(required=True)

    event_date = DateTimeField(required=True)

    total_seats = IntField(
        required=True,
        min_value=1
    )

    created_at = DateTimeField(default=datetime.utcnow)

    meta = {
        "collection": "events",
        "indexes": ["event_date"]
    }