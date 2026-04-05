from datetime import datetime, timedelta
from models.seat_model import Seat

RESERVATION_EXPIRY_MINUTES = 5


def release_expired_reservations():

    expiry_time = datetime.utcnow() - timedelta(minutes=RESERVATION_EXPIRY_MINUTES)

    expired_seats = Seat.objects(
        status="RESERVED",
        reserved_at__lte=expiry_time
    )

    count = 0

    for seat in expired_seats:
        seat.status = "AVAILABLE"
        seat.reserved_by = None
        seat.reserved_at = None
        seat.save()
        count += 1

    return count