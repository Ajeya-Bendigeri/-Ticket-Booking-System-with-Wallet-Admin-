from flask import Blueprint, request
from middleware.auth_middleware import token_required
from services.booking_service import confirm_booking

booking_bp = Blueprint("booking", __name__, url_prefix="/api/bookings")


@booking_bp.route("/confirm", methods=["POST"])
@token_required
def confirm(current_user):
    """
    Confirm Booking
    ---
    tags:
      - Booking
    description: Confirm a seat booking after reservation and wallet payment
    parameters:
      - name: Authorization
        in: header
        type: string
        required: true
        description: JWT token in format `Bearer <token>`
      - name: body
        in: body
        required: true
        schema:
          properties:
            event_id:
              type: string
              example: 665a1234567890abcdef123
            seats:
              type: array
              items:
                type: string
              example: ["A1", "A2"]
    responses:
      200:
        description: Booking confirmed successfully
      400:
        description: Booking failed (insufficient balance, seats not reserved, etc.)
      401:
        description: Unauthorized request
    """

    data = request.get_json()

    event_id = data.get("event_id")
    seats = data.get("seats")

    return confirm_booking(
        current_user,
        event_id,
        seats
    )