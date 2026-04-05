from flask import Blueprint, request
from services.seat_service import create_seats, get_event_seats
from middleware.auth_middleware import token_required

seat_bp = Blueprint("seats", __name__, url_prefix="/api/seats")


# Admin create seats
@seat_bp.route("/create", methods=["POST"])
@token_required
def create(current_user):
    """
    Create Seats for Event
    ---
    tags:
      - Seats
    description: Admin creates seats for a specific event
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
            total_seats:
              type: integer
              example: 50
            price:
              type: integer
              example: 200
    responses:
      201:
        description: Seats created successfully
      400:
        description: Invalid input
      401:
        description: Unauthorized request
    """

    data = request.get_json()

    event_id = data.get("event_id")
    total_seats = data.get("total_seats")
    price = data.get("price")

    return create_seats(event_id, total_seats, price)


# Get seats of event
@seat_bp.route("/<event_id>", methods=["GET"])
def get_seats(event_id):
    """
    Get Seats for Event
    ---
    tags:
      - Seats
    description: Retrieve all seats for a given event
    parameters:
      - name: event_id
        in: path
        type: string
        required: true
        example: 665a1234567890abcdef123
    responses:
      200:
        description: List of seats
      404:
        description: Event not found
    """

    return get_event_seats(event_id)