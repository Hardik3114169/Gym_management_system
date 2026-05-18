# File Use: This file defines the router for the admin dashboard.
# It provides statistics like total members, revenue, and attendance.

# pyrefly: ignore [missing-import]
from fastapi import APIRouter, Depends

# pyrefly: ignore [missing-import]
from sqlalchemy.orm import Session

from data.dependencies import get_db

from models.member import Member
from models.payment import Payment
from models.attendance import Attendance

from datetime import date


router = APIRouter(
    tags=["Dashboard"]
)


# Endpoint to get statistics for the dashboard.
@router.get("/dashboard/stats")
def dashboard_stats(

    db: Session = Depends(get_db)
):

    total_members = db.query(Member).count()


    total_revenue = 0

    payments = db.query(Payment).all()

    for payment in payments:

        total_revenue += payment.amount


    # Self-healing block: Auto-calculate and save membership_end_date for existing members who have it set to NULL
    members_to_update = db.query(Member).filter(
        Member.membership_end_date == None,
        Member.membership_plan_name != None
    ).all()

    if members_to_update:
        from datetime import timedelta
        from models.membership import MembershipPlan
        for m in members_to_update:
            plan = db.query(MembershipPlan).filter(
                MembershipPlan.plan_name == m.membership_plan_name
            ).first()
            if plan and m.membership_start_date:
                m.membership_end_date = m.membership_start_date + timedelta(days=plan.duration_months * 30)
        db.commit()

    active_memberships = db.query(Member).filter(
        Member.membership_end_date >= date.today()
    ).count()


    pending_payments = db.query(Member).filter(
        Payment.status == "Pending"
    ).count()


    today_attendance = db.query(Attendance).filter(
        Attendance.date == date.today()
    ).count()


    return {

        "total_members": total_members,

        "total_revenue": total_revenue,

        "active_memberships": active_memberships,

        "pending_payments": pending_payments,

        "today_attendance": today_attendance
    }