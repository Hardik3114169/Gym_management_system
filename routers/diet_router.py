# File Use: This file defines the routes for managing diet plans.
# It allows creating, reading, updating, and deleting diet plans.

# pyrefly: ignore [missing-import]
from data.auth_dependencies import allow_roles

# pyrefly: ignore [missing-import]
from fastapi import APIRouter, Depends

# pyrefly: ignore [missing-import]
from sqlalchemy.orm import Session

from data.dependencies import get_db

from models.diet import DietPlan

from models.member import Member

from schemas.diet_schema import (
    DietPlanCreate
)

router = APIRouter()


# Endpoint to get all diet plans. Accessible by members, admins, and trainers.
@router.get("/diet-plans")
def get_diet_plans(

    db: Session = Depends(get_db),

    current_user = Depends(
        allow_roles(["member","admin","trainer"])
    )
):

    diets = db.query(DietPlan).all()

    return diets

# Endpoint to add a new diet plan. Only admins and trainers can add plans.
@router.post("/diet-plans")
def add_diet_plan(

    diet: DietPlanCreate,

    current_user = Depends(
        allow_roles(["admin","trainer"])
    ),

    db: Session = Depends(get_db)
):

    # Check member exists

    member = db.query(Member).filter(
        Member.id == diet.member_id
    ).first()

    if not member:

        return {
            "message": "Member not found"
        }

    # Create diet plan

    new_diet = DietPlan(

        member_id=diet.member_id,

        goal=diet.goal,

        daily_calories=diet.daily_calories,

        meal_plan=diet.meal_plan
    )
    if db.query(DietPlan).filter(
        DietPlan.member_id == diet.member_id
    ).first():
        return {
            "message": "Diet plan already exists"
        }
    else:
        db.add(new_diet)
        db.commit()
        db.refresh(new_diet)
        return {
            "message": "Diet plan added successfully",
            "diet_id": new_diet.id
        }


# Endpoint to update an existing diet plan. Only admins and trainers can update plans.
@router.put("/diet-plans/{diet_id}")
def update_diet_plan(

    diet_id: int,

    updated_diet: DietPlanCreate,

    current_user = Depends(
        allow_roles(["admin","trainer"])
    ),

    db: Session = Depends(get_db)
):

    diet = db.query(DietPlan).filter(
        DietPlan.id == diet_id
    ).first()

    if not diet:

        return {
            "message": "Diet plan not found"
        }

    diet.goal = updated_diet.goal

    diet.daily_calories = (
        updated_diet.daily_calories
    )

    diet.meal_plan = updated_diet.meal_plan

    db.commit()

    return {
        "message": "Diet plan updated successfully"
    }

# Endpoint to delete a diet plan. Only admins and trainers can delete plans.
@router.delete("/diet-plans/{diet_id}")
def delete_diet_plan(

    diet_id: int,

    current_user = Depends(
        allow_roles(["admin", "trainer"])
    ),

    db: Session = Depends(get_db)
):

    diet = db.query(DietPlan).filter(
        DietPlan.id == diet_id
    ).first()

    if not diet:

        return {
            "message": "Diet plan not found"
        }

    db.delete(diet)

    db.commit()

    return {
        "message": "Diet plan deleted successfully"
    }