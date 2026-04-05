from flask import Blueprint, request
from middleware.auth_middleware import token_required
from services.cancellation_service import cancel_booking

cancel_bp = Blueprint("cancel", __name__, url_prefix="/api/cancellations")


@cancel_bp.route("/cancel_booking", methods=["POST"])
@token_required
def cancel(current_user):
    """
    Cancel Booking
    ---
    tags:
      - Booking
    description: Cancel a confirmed booking and refund wallet amount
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
            booking_id:
              type: string
              example: 665b1234567890abcdef456
    responses:
      200:
        description: Booking cancelled successfully and wallet refunded
      400:
        description: Invalid booking or cancellation not allowed
      401:
        description: Unauthorized request
    """

    data = request.get_json()

    return cancel_booking(
        current_user,
        data.get("booking_id")
    )