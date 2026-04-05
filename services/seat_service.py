from models.seat_model import Seat
from models.event_model import Event

def create_seats(event_id, total_seats, price):

    event = Event.objects(id=event_id).first()

    if not event:
        return {"error": "Event not found"}, 404

    seats = []

    for i in range(1, total_seats + 1):

        seat = Seat(
            event=event,
            seat_number=f"A{i}",
            price=price,
            is_booked=False
        )

        seat.save()
        seats.append(seat.seat_number)

    return {
        "message": "Seats created successfully",
        "seats": seats,
    }, 201


def get_event_seats(event_id):

    event = Event.objects(id=event_id).first()

    if not event:
        return {"error": "Event not found"}, 404

    seats = Seat.objects(event=event)

    seat_list = []

    for s in seats:
        seat_list.append({
            "seat_number": s.seat_number,
            "status": s.status,
            "price": s.price
        })

    return {"seats": seat_list}, 201