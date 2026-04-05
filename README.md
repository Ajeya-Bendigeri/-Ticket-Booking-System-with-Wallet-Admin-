# 🎟 Ticket Booking System with Wallet & Admin Dashboard

A full-stack ticket booking system built using **Python (Flask), MongoDB, and React**.  
The platform allows users to browse events, reserve seats, manage wallet balance, and confirm bookings, while administrators can monitor events, bookings, and transactions.

This project demonstrates backend architecture, concurrency handling, wallet transactions, and seat reservation logic similar to real-world platforms like **BookMyShow or Ticketmaster**.

---

# 🚀 Features

## 👤 User Features

- User registration and login
- JWT-based authentication
- Wallet system
- Add money to wallet
- View wallet balance
- View wallet transaction history
- Browse events
- Seat selection with visual layout
- Reserve seats (temporary lock)
- Confirm booking with wallet payment
- View booking history

---

## 🪑 Seat Reservation System

Seat states follow a strict lifecycle:


### Reservation Rules

- Seats are **temporarily reserved**
- Reservation expires automatically
- Prevents **double booking**
- Ensures **atomic booking transactions**

---

## 💳 Wallet System

Users can:

- Add money to wallet
- Pay for bookings
- Receive refunds if booking is cancelled

Each transaction is recorded in a **wallet ledger**.

Example transaction types:


### Reservation Rules

- Seats are **temporarily reserved**
- Reservation expires automatically
- Prevents **double booking**
- Ensures **atomic booking transactions**

---

## 👨‍💼 Admin Features

Admins can:

- Create and manage events
- Monitor bookings
- Monitor wallet transactions
- View system activity

Admin APIs are protected using **role-based access control**.

---

---

# ⚙️ Backend Tech Stack

- Python
- Flask
- MongoEngine
- MongoDB
- JWT Authentication
- REST API Design

---

# 🔐 Authentication

Authentication is implemented using **JWT tokens**.


---

# 🧪 Example Booking Flow

1. User logs in
2. Adds money to wallet
3. Selects event
4. Chooses seats
5. Reserves seats
6. Confirms booking
7. Wallet balance is deducted
8. Booking record is created

---

# ⚡ Important Backend Concepts Implemented

This project demonstrates several important backend engineering concepts:

### Concurrency Handling
Prevents multiple users from booking the same seat.

### Atomic Transactions
Booking and wallet deduction occur together.

### Reservation Timeout
Seats are temporarily locked before confirmation.

### Ledger-Based Wallet System
Every wallet change is recorded as a transaction.

### Role-Based Access Control
Admin-only endpoints for monitoring system activity.

---

# 🛠 Installation

## Clone Repository
# 🚀 Clone the Repository

```bash
git clone https://github.com/Ajeya-Bendigeri/-Ticket-Booking-System-with-Wallet-Admin-
cd ticket-booking-system

# Create Virtual Environment

python -m venv venv 

# Activate environment 

venv\Script\activate (Windows)

source venv/bin/activate (Linux or mac)

#pip install -r requirements.txt

pip install -r requirements.txt

# Start and Bacend server 

python app.py 

server will starts on http://127.0.0.1:5000
