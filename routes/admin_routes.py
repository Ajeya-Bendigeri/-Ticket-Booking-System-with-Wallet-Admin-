from flask import Blueprint
from middleware.auth_middleware import token_required
from services.admin_service import get_all_bookings, get_all_transactions

admin_bp = Blueprint("admin", __name__, url_prefix="/api/admin")


@admin_bp.route("/bookings", methods=["GET"])
@token_required
def bookings(current_user):
    """
    Get All Bookings (Admin)
    ---
    tags:
      - Admin
    description: Retrieve all bookings in the system. Only accessible by admin users.
    parameters:
      - name: Authorization
        in: header
        type: string
        required: true
        description: JWT token in format `Bearer <token>`
    responses:
      200:
        description: List of all bookings
      403:
        description: Admin access required
    """

    if current_user.role != "admin":
        return {"error": "Admin access required"}, 403

    return get_all_bookings()


@admin_bp.route("/transactions", methods=["GET"])
@token_required
def transactions(current_user):
    """
    Get All Wallet Transactions (Admin)
    ---
    tags:
      - Admin
    description: Retrieve all wallet transactions across users.
    parameters:
      - name: Authorization
        in: header
        type: string
        required: true
        description: JWT token in format `Bearer <token>`
    responses:
      200:
        description: List of all transactions
      403:
        description: Admin access required
    """

    if current_user.role != "admin":
        return {"error": "Admin access required"}, 403

    return get_all_transactions()