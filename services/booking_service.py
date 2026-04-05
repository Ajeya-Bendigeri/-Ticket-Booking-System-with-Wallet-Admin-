from models.seat_model import Seat
from models.booking_model import Booking
from models.event_model import Event
from services.wallet_service import debit_wallet


SEAT_PRICE = 50000   # ₹500 per seat


def confirm_booking(user, event_id, seat_numbers):

    event = Event.objects(id=event_id).first()

    if not event:
        return {"error": "Event not found"}, 404

    seats = Seat.objects(
        event=event,
        seat_number__in=seat_numbers,
        reserved_by=user,
        status="RESERVED"
    )

    if len(seats) != len(seat_numbers):
        return {"error": "Seats not reserved"}, 400

    total_amount = SEAT_PRICE * len(seats)

    # 💳 debit wallet first
    wallet_response, status = debit_wallet(user, total_amount)

    if status != 200:
        return wallet_response, status

    # 🎟 confirm seats
    for seat in seats:
        seat.status = "BOOKED"
        seat.save()

    booking = Booking(
        user=user,
        event=event,
        seats=list(seats),
        total_amount=total_amount
    )

    booking.save()

    return {
        "message": "Booking confirmed",
        "booking_id": str(booking.id),
        "total_amount": total_amount
    }, 200