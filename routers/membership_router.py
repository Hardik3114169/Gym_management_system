# File Use: This file defines the routes for managing membership plans.
# It allows creating, reading, updating, and deleting membership plans.

# pyrefly: ignore [missing-import]
from fastapi import APIRouter, Depends

# pyrefly: ignore [missing-import]
from sqlalchemy.orm import Session

# pyrefly: ignore [missing-import]
from data.dependencies import get_db

from models.membership import MembershipPlan

from schemas.membership_schema import (
    MembershipPlanCreate
)
from data.auth_dependencies import allow_roles

router = APIRouter()

# Endpoint to get all membership plans. Accessible by members, admins, and trainers.
@router.get("/membership-plans")
def get_membership_plans(

    current_user = Depends(
        allow_roles(["member","admin","trainer"])
    ),

    db: Session = Depends(get_db)
):

    plans = db.query(
        MembershipPlan
    ).all()

    return plans

# Endpoint to add a new membership plan. Only admins can add plans.
@router.post("/membership-plans")
def add_membership_plan(

    plan: MembershipPlanCreate,

    current_user = Depends(
        allow_roles(["admin"])
    ),

    db: Session = Depends(get_db)
):

    new_plan = MembershipPlan(

        plan_name=plan.plan_name,

        duration_months=plan.duration_months,

        price=plan.price
    )
    if db.query(MembershipPlan).filter(
        MembershipPlan.plan_name == plan.plan_name
    ).first():
        return {
            "message": "Membership plan already exists"
        }
    else:
        db.add(new_plan)
        db.commit()
        db.refresh(new_plan)
        return {
            "message": "Membership plan added successfully",
            "plan_id": new_plan.id
        }

# Endpoint to update an existing membership plan. Only admins can update plans.
@router.put("/membership-plans/{plan_id}")
def update_membership_plan(

    plan_id: int,

    updated_plan: MembershipPlanCreate,
    
    current_user = Depends(
        allow_roles(["admin"])
    ),

    db: Session = Depends(get_db)
):

    plan = db.query(
        MembershipPlan
    ).filter(
        MembershipPlan.id == plan_id
    ).first()

    if not plan:

        return {
            "message": "Plan not found"
        }

    plan.plan_name = updated_plan.plan_name

    plan.duration_months = (
        updated_plan.duration_months
    )

    plan.price = updated_plan.price

    db.commit()

    return {
        "message": (
            "Membership plan updated successfully"
        )
    }

# Endpoint to delete a membership plan. Only admins can delete plans.
@router.delete("/membership-plans/{plan_id}")
def delete_membership_plan(

    plan_id: int,

    current_user = Depends(
        allow_roles(["admin"])
    ),

    db: Session = Depends(get_db)
):

    plan = db.query(
        MembershipPlan
    ).filter(
        MembershipPlan.id == plan_id
    ).first()

    if not plan:

        return {
            "message": "Plan not found"
        }

    db.delete(plan)

    db.commit()

    return {
        "message": (
            "Membership plan deleted successfully"
        )
    }