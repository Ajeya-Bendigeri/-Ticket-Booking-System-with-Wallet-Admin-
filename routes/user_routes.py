from flask import Blueprint
from middleware.auth_middleware import token_required

user_bp = Blueprint("user", __name__, url_prefix="/api/user")


@user_bp.route("/profile", methods=["GET"])
@token_required
def profile(current_user):
    """
    Get User Profile
    ---
    tags:
      - User
    description: Retrieve profile details of the logged-in user
    parameters:
      - name: Authorization
        in: header
        type: string
        required: true
        description: JWT token in format `Bearer <token>`
    responses:
      200:
        description: User profile information
        schema:
          properties:
            email:
              type: string
              example: user@example.com
            role:
              type: string
              example: user
      401:
        description: Unauthorized request
    """

    return {
        "email": current_user.email,
        "role": current_user.role
    }