from flask import Blueprint
from middleware.auth_middleware import token_required
from services.history_service import get_user_bookings, get_wallet_transactions

history_bp = Blueprint("history", __name__, url_prefix="/api/history")


@history_bp.route("/my-bookings", methods=["GET"])
@token_required
def my_bookings(current_user):
    """
    Get User Booking History
    ---
    tags:
      - History
    description: Retrieve all bookings made by the logged-in user
    parameters:
      - name: Authorization
        in: header
        type: string
        required: true
        description: JWT token in format `Bearer <token>`
    responses:
      200:
        description: List of user bookings
      401:
        description: Unauthorized request
    """

    return get_user_bookings(current_user)


@history_bp.route("/wallet-transactions", methods=["GET"])
@token_required
def wallet_transactions(current_user):
    """
    Get Wallet Transaction History
    ---
    tags:
      - History
    description: Retrieve wallet transaction history for the logged-in user
    parameters:
      - name: Authorization
        in: header
        type: string
        required: true
        description: JWT token in format `Bearer <token>`
    responses:
      200:
        description: List of wallet transactions
      401:
        description: Unauthorized request
    """

    return get_wallet_transactions(current_user)