from flask import Blueprint, request
from middleware.auth_middleware import token_required
from services.wallet_service import add_money, get_wallet_balance

wallet_bp = Blueprint("wallet", __name__, url_prefix="/api/wallet")


@wallet_bp.route("/add_money", methods=["POST"])
@token_required
def add(current_user):
    """
    Add Money to Wallet
    ---
    tags:
      - Wallet
    description: Add money to the logged-in user's wallet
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
            amount:
              type: integer
              example: 1000
    responses:
      200:
        description: Money added successfully
      400:
        description: Invalid amount
      401:
        description: Unauthorized request
    """

    data = request.get_json()
    amount = data.get("amount")

    return add_money(current_user, amount)


@wallet_bp.route("/balance", methods=["GET"])
@token_required
def balance(current_user):
    """
    Get Wallet Balance
    ---
    tags:
      - Wallet
    description: Retrieve current wallet balance for the logged-in user
    parameters:
      - name: Authorization
        in: header
        type: string
        required: true
        description: JWT token in format `Bearer <token>`
    responses:
      200:
        description: Wallet balance
        schema:
          properties:
            balance:
              type: integer
              example: 1500
      401:
        description: Unauthorized request
    """

    return get_wallet_balance(current_user)