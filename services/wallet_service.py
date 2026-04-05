from datetime import datetime
from models.wallet_model import Wallet
from models.wallet_transaction import Wallet_transaction


def add_money(user, amount):

    if amount <= 0:
        return {"error": "Invalid amount"}, 400

    wallet = Wallet.objects(user=user).first()

    if not wallet:
        wallet = Wallet(user=user, balance=0)
        wallet.save()

    wallet.balance += amount
    wallet.updated_at = datetime.utcnow()
    wallet.save()

    Wallet_transaction(
        user=user,
        amount=amount,
        transaction_type="credit",
        status="success",
        description="Wallet top-up"
    ).save()

    return {
        "message": "Money added successfully",
        "balance": wallet.balance
    }, 200


def get_wallet_balance(user):

    wallet = Wallet.objects(user=user).first()

    if not wallet:
        return {"balance": 0}, 200

    return {
        "balance": wallet.balance
    }, 200



def debit_wallet(user, amount, reference_id=None):

    wallet = Wallet.objects(user=user).first()

    if not wallet:
        return {"error": "Wallet not found"}, 404

    if wallet.balance < amount:
        return {"error": "Insufficient balance"}, 400

    wallet.balance -= amount
    wallet.updated_at = datetime.utcnow()
    wallet.save()

    Wallet_transaction(
        user=user,
        amount=amount,
        transaction_type="debit",
        status="success",
        reference_id=reference_id,
        description="Seat booking payment"
    ).save()

    return {"message": "Wallet debited"}, 200


def refund_wallet(user, amount, reference_id=None):

    wallet = Wallet.objects(user=user).first()

    if not wallet:
        return {"error": "Wallet not found"}, 404

    wallet.balance += amount
    wallet.updated_at = datetime.utcnow()
    wallet.save()

    Wallet_transaction(
        user=user,
        amount=amount,
        transaction_type="refund",
        status="success",
        reference_id=reference_id,
        description="Booking refund"
    ).save()

    return {"message": "Refund successful"}, 200