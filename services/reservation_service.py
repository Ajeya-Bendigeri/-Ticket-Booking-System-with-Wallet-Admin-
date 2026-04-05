from datetime import datetime, timedelta
from models.seat_model import Seat


RESERVATION_TIME = 5


def reserve_seats(user, event_id, seat_numbers):

    seats = Seat.objects(
        event=event_id,
        seat_number__in=seat_numbers
    )

    if len(seats) != len(seat_numbers):
        return {"error": "Some seats not found"}, 404

    for seat in seats:

        if seat.status != "AVAILABLE":
            return {"error": f"Seat {seat.seat_number} not available"}, 400

    for seat in seats:

        seat.status = "RESERVED"
        seat.reserved_by = user
        seat.reserved_at = datetime.utcnow()

        seat.save()

    return {
        "message": "Seats reserved successfully",
        "expires_in": "5 minutes"
    }, 201