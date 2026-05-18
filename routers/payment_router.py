# File Use: This file defines the routes for managing payments.
# It allows recording and viewing payments.

# pyrefly: ignore [missing-import]
from fastapi import APIRouter, Depends, HTTPException

# pyrefly: ignore [missing-import]
from sqlalchemy.orm import Session

# pyrefly: ignore [missing-import]
from datetime import datetime

# pyrefly: ignore [missing-import]
from data.dependencies import get_db    

from models.payment import Payment

from models.member import Member

from schemas.payment_schema import (
    PaymentCreate
)
from data.auth_dependencies import allow_roles
from models.notification import Notification

router = APIRouter()

# Endpoint to get all payments. Only accessible by admins.
@router.get("/payments")
def get_payments(
    current_user = Depends(
        allow_roles(["admin"])
    ),

    db: Session = Depends(get_db)
):

    payments = db.query(Payment).all()

    return payments

# Endpoint to add a new payment. Only admins can add payments.
@router.post("/payments")
def add_payment(

    payment: PaymentCreate,

    current_user = Depends(
        allow_roles(["admin"])
    ),

    db: Session = Depends(get_db)
):

    # Check member exists

    member = db.query(Member).filter(
        Member.id == payment.member_id
    ).first()

    if not member:

        return {
            "message": "Member not found"
        }

    # Create payment

    new_payment = Payment(

        member_id=payment.member_id,

        amount=payment.amount,

        payment_method=payment.payment_method,

        payment_date=datetime.now(),

        status="Paid"
    )

    if payment.status == "Pending":

        notification = Notification(

            message=(
                f"Payment pending for member "
                f"{member.name}"
            )
        )

        db.add(notification)
    
    if db.query(Payment).filter(
        Payment.member_id == payment.member_id
    ).first():
        return {
            "message": "Payment already exists"
        }
    else:
        db.add(new_payment)
        db.commit()
        db.refresh(new_payment)
        return {
            "message": "Payment added successfully",
            "payment_id": new_payment.id
        }

# Endpoint to update a payment. Only admins can update payments.
@router.put("/payments/{payment_id}")
def update_payment(

    payment_id: int,

    updated_payment: PaymentCreate,

    current_user = Depends(
        allow_roles(["admin"])
    ),

    db: Session = Depends(get_db)
):

    payment = db.query(Payment).filter(
        Payment.id == payment_id
    ).first()

    if not payment:

        return {
            "message": "Payment not found"
        }

    payment.amount = updated_payment.amount

    payment.payment_method = (
        updated_payment.payment_method
    )

    db.commit()

    return {
        "message": "Payment updated successfully"
    }


# Endpoint to delete a payment. Only admins can delete payments.
@router.delete("/payments/{payment_id}")
def delete_payment(

    payment_id: int,

    current_user = Depends(
        allow_roles(["admin"])
    ),

    db: Session = Depends(get_db)
):

    payment = db.query(Payment).filter(
        Payment.id == payment_id
    ).first()

    if not payment:

        return {
            "message": "Payment not found"
        }

    db.delete(payment)

    db.commit()

    return {
        "message": "Payment deleted successfully"
    }
