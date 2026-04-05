from flask import Blueprint, request
from services.event_service import create_event, get_all_events, get_event
from middleware.auth_middleware import token_required

event_bp = Blueprint("events", __name__, url_prefix="/api/events")


# Admin creates event
@event_bp.route("/create", methods=["POST"])
@token_required
def create(current_user):
    """
    Create Event
    ---
    tags:
      - Events
    description: Admin creates a new event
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
            title:
              type: string
              example: Rock Concert
            description:
              type: string
              example: Live music performance
            location:
              type: string
              example: Bangalore
            total_seats:
              type: integer
              example: 100
    responses:
      201:
        description: Event created successfully
      400:
        description: Invalid event data
      401:
        description: Unauthorized
    """

    data = request.get_json()
    return create_event(data)


# Get all events
@event_bp.route("/", methods=["GET"])
def events():
    """
    Get All Events
    ---
    tags:
      - Events
    description: Retrieve list of all available events
    responses:
      200:
        description: List of events
    """

    return get_all_events()


# Get single event
@event_bp.route("/<event_id>", methods=["GET"])
def single_event(event_id):
    """
    Get Event by ID
    ---
    tags:
      - Events
    description: Retrieve a single event using its ID
    parameters:
      - name: event_id
        in: path
        type: string
        required: true
        example: 665a1234567890abcdef123
    responses:
      200:
        description: Event details
      404:
        description: Event not found
    """

    return get_event(event_id)