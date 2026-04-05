from models.booking_model import Booking
from models.seat_model import Seat
from services.wallet_service import refund_wallet


def cancel_booking(user, booking_id):

    booking = Booking.objects(id=booking_id).first()

    if not booking:
        return {"error": "Booking not found"}, 404

    if booking.booking_status == "CANCELLED":
        return {"error": "Booking already cancelled"}, 400

    # release seats
    for seat in booking.seats:
        seat.status = "AVAILABLE"
        seat.reserved_by = None
        seat.reserved_at = None
        seat.save()

    # refund wallet
    refund_wallet(
        booking.user,
        booking.total_amount,
        reference_id=str(booking.id)
    )

    booking.booking_status = "CANCELLED"
    booking.payment_status = "REFUNDED"
    booking.save()

    return {
        "message": "Booking cancelled and refund processed"
    }, 200