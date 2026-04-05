from flask import Flask, request, jsonify
from database.db import connect_db
from routes.auth_routes import auth_bp
from middleware.auth_middleware import token_required
from routes.user_routes import user_bp
from routes.event_routes import event_bp
from routes.seat_routes import seat_bp
from routes.reservation_routes import reservation_bp
from routes.booking_routes import booking_bp
from routes.wallet_routes import wallet_bp
from apscheduler.schedulers.background import BackgroundScheduler
from services.reservation_cleanup_service import release_expired_reservations
from routes.cancellation_routes import cancel_bp
from routes.history_routes import history_bp
from routes.admin_routes import admin_bp
from flask_cors import CORS
from flasgger import Swagger

app = Flask(__name__)
CORS(app)
connect_db()

swagger = Swagger(app, template={
    "info": {
        "title": "Ticket Booking System API",
        "description": "API documentation for Ticket Booking System",
        "version": "1.0.0"
    }
})

app.register_blueprint(auth_bp, url_prefix="/api/auth")
app.register_blueprint(user_bp, url_prefix="/api/user")
app.register_blueprint(event_bp, url_prefix="/api/events")
app.register_blueprint(seat_bp, url_prefix="/api/seats")
app.register_blueprint(reservation_bp, url_prefix="/api/reservations")
app.register_blueprint(booking_bp, url_prefix="/api/bookings")
app.register_blueprint(wallet_bp, url_prefix="/api/wallet")
app.register_blueprint(cancel_bp, url_prefix="/api/cancellations")
app.register_blueprint(history_bp, url_prefix="/api/history")
app.register_blueprint(admin_bp, url_prefix="/api/admin")

scheduler = BackgroundScheduler()

scheduler.add_job(
    func=release_expired_reservations,
    trigger="interval",
    seconds=60
)

scheduler.start()

@app.route('/')
def home():
    return {"message": "Welcome to the Ticket Booking System API!"}

if __name__ == "__main__":
    app.run(debug=True)
