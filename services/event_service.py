from models.event_model import Event
from datetime import datetime

def create_event(data):

    event_date = datetime.fromisoformat(data.get("event_date"))

    event = Event(
        name=data.get("name"),
        description=data.get("description"),
        location=data.get("location"),
        event_date=event_date,
        total_seats=data.get("total_seats")
    )

    event.save()

    return {
        "message": "Event created successfully",
        "event_id": str(event.id)
    }, 201


def get_all_events():

    events = Event.objects()

    event_list = []

    for e in events:
        event_list.append({
            "id": str(e.id),
            "name": e.name,
            "location": e.location,
            "event_date": e.event_date,
            "total_seats": e.total_seats
        })

    return {"events": event_list}, 201


def get_event(event_id):

    event = Event.objects(id=event_id).first()

    if not event:
        return {"error": "Event not found"}, 404

    return {
        "id": str(event.id),
        "name": event.name,
        "description": event.description,
        "location": event.location,
        "event_date": event.event_date,
        "total_seats": event.total_seats
    }, 201