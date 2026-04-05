from models.booking_model import Booking
from models.wallet_transaction import Wallet_transaction


def get_user_bookings(user):

    bookings = Booking.objects(user=user)

    result = []

    for b in bookings:
        result.append({
            "booking_id": str(b.id),
            "event": str(b.event.id),
            "seats": [seat.seat_number for seat in b.seats],
            "total_amount": b.total_amount,
            "booking_status": b.booking_status,
            "payment_status": b.payment_status,
            "created_at": b.created_at
        })

    return {"bookings": result}, 200




def get_wallet_transactions(user):

    transactions = Wallet_transaction.objects(user=user)

    result = []

    for t in transactions:
        result.append({
            "amount": t.amount,
            "type": t.transaction_type,
            "status": t.status,
            "reference_id": t.reference_id,
            "description": t.description,
            "created_at": t.created_at
        })

    return {"transactions": result}, 200