# pyrefly: ignore [missing-import]
from fastapi import (

    APIRouter,

    Depends
)

# pyrefly: ignore [missing-import]
from sqlalchemy.orm import Session

# pyrefly: ignore [missing-import]
from sqlalchemy import func

# pyrefly: ignore [missing-import]
from datetime import date

from data.dependencies import (
    get_db
)

from models.member import Member

from models.payment import Payment

from data.auth_dependencies import (
    allow_roles
)

from models.attendance import Attendance


router = APIRouter()

@router.get("/active-members")
def get_active_members(

    current_user = Depends(
        allow_roles(["admin"])
    ),

    db: Session = Depends(get_db)
):

    today = date.today()

    active_members = db.query(Member).filter(

        Member.membership_end_date >= today

    ).count()

    return {

        "total_active_members":
        active_members
    }

@router.get("/total-revenue")
def get_total_revenue(

    current_user = Depends(
        allow_roles(["admin"])
    ),

    db: Session = Depends(get_db)
):

    total_revenue = db.query(

        func.sum(Payment.amount)

    ).scalar()

    return {

        "total_revenue":
        total_revenue or 0
    }

@router.get("/active-memberships")
def get_active_memberships(

    current_user = Depends(
        allow_roles(["admin"])
    ),

    db: Session = Depends(get_db)
):

    today = date.today()

    active_memberships = db.query(
        Member
    ).filter(

        Member.membership_end_date >= today

    ).count()

    return {

        "active_memberships":
        active_memberships
    }

@router.get("/pending-payments")
def get_pending_payments(

    current_user = Depends(
        allow_roles(["admin"])
    ),

    db: Session = Depends(get_db)
):

    pending_payments = db.query(
        Payment
    ).filter(

        Payment.status == "Pending"

    ).count()

    return {

        "pending_payments":
        pending_payments
    }   



@router.get("/today-attendance")
def get_today_attendance(

    current_user = Depends(
        allow_roles(["admin"])
    ),

    db: Session = Depends(get_db)
):

    today = date.today()

    today_attendance = db.query(
        Attendance
    ).filter(

        Attendance.attendance_date == today

    ).count()

    return {

        "today_attendance":
        today_attendance
    }

@router.get("/total-attendance")
def get_total_attendance(

    current_user = Depends(
        allow_roles(["admin"])
    ),

    db: Session = Depends(get_db)
):

    total_attendance = db.query(
        Attendance
    ).count()

    return {

        "total_attendance":
        total_attendance
    }

@router.get("/member-attendance/{member_id}")
def get_member_attendance(

    member_id: int,

    current_user = Depends(
        allow_roles(["admin"])
    ),

    db: Session = Depends(get_db)
):

    attendance_count = db.query(
        Attendance
    ).filter(

        Attendance.member_id == member_id

    ).count()

    return {

        "member_id": member_id,

        "attendance_count":
        attendance_count
    }