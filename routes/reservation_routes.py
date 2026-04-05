from flask import Blueprint, request
from middleware.auth_middleware import token_required
from services.reservation_service import reserve_seats

reservation_bp = Blueprint("reservation", __name__, url_prefix="/api/reservations")


@reservation_bp.route("/reserve", methods=["POST"])
@token_required
def reserve(current_user):
    """
    Reserve Seats
    ---
    tags:
      - Reservation
    description: Temporarily reserve seats for an event before confirming booking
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
        description: Seats reserved successfully
      400:
        description: Seats unavailable or reservation failed
      401:
        description: Unauthorized request
    """

    data = request.get_json()

    return reserve_seats(
        current_user,
        data.get("event_id"),
        data.get("seats")
    )