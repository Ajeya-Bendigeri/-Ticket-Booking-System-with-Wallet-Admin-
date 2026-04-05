from models.booking_model import Booking
from models.wallet_transaction import Wallet_transaction

def get_all_bookings():

    bookings = Booking.objects()

    result = []

    for b in bookings:
        result.append({
            "booking_id": str(b.id),
            "user": str(b.user.id),
            "event": str(b.event.id),
            "seats": [seat.seat_number for seat in b.seats],
            "amount": b.total_amount,
            "status": b.booking_status
        })

    return {"bookings": result}, 200


def get_all_transactions():

    transactions = Wallet_transaction.objects()

    result = []

    for t in transactions:
        result.append({
            "user": str(t.user.id),
            "amount": t.amount,
            "type": t.transaction_type,
            "status": t.status,
            "created_at": t.created_at
        })

    return {"transactions": result}, 200