from mongoengine import connect

def connect_db():
    connect(
        db='ticket_booking_system',
        host='localhost',
        port=27017
    )  
