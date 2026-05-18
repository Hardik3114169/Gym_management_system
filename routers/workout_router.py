# File Use: This file defines the routes for managing workout plans.
# It allows creating, reading, updating, and deleting workout plans.

# pyrefly: ignore [missing-import]
from fastapi import APIRouter, Depends

# pyrefly: ignore [missing-import]
from sqlalchemy.orm import Session

from data.dependencies import get_db

from models.workout import WorkoutPlan

from models.member import Member

from schemas.workout_schema import (
    WorkoutPlanCreate
)

from data.auth_dependencies import allow_roles


router = APIRouter()

# Endpoint to get all workout plans. Accessible by members and trainers.
@router.get("/workout-plans")
def get_workout_plans(

    current_user = Depends(
        allow_roles(["member", "trainer"])
    ),
    db: Session = Depends(get_db)
):

    workouts = db.query(
        WorkoutPlan
    ).all()

    return workouts

# Endpoint to add a new workout plan. Accessible by members and trainers.
@router.post("/workout-plans")
def add_workout_plan(

    workout: WorkoutPlanCreate,

    current_user = Depends(
        allow_roles(["member", "trainer"])
    ),

    db: Session = Depends(get_db)
):

    # Check member exists

    member = db.query(Member).filter(
        Member.id == workout.member_id
    ).first()

    if not member:

        return {
            "message": "Member not found"
        }

    # Create workout plan

    new_workout = WorkoutPlan(

        member_id=workout.member_id,

        trainer_name=workout.trainer_name,

        goal=workout.goal,

        schedule=workout.schedule
    )

    if db.query(WorkoutPlan).filter(
        WorkoutPlan.member_id == workout.member_id
    ).first():
        return {
            "message": "Workout plan already exists"
        }
    else:
        db.add(new_workout)
        db.commit()
        db.refresh(new_workout)
        return {
            "message": "Workout plan added successfully",
            "workout_id": new_workout.id
        }

# Endpoint to update a workout plan. Accessible by members and trainers.
@router.put("/workout-plans/{workout_id}")
def update_workout_plan(

    workout_id: int,

    updated_workout: WorkoutPlanCreate,

    current_user = Depends(
        allow_roles(["member", "trainer"])
    ),

    db: Session = Depends(get_db)
):

    workout = db.query(
        WorkoutPlan
    ).filter(
        WorkoutPlan.id == workout_id
    ).first()

    if not workout:

        return {
            "message": "Workout plan not found"
        }

    workout.trainer_name = (
        updated_workout.trainer_name
    )

    workout.goal = updated_workout.goal

    workout.schedule = (
        updated_workout.schedule
    )

    db.commit()

    return {
        "message": (
            "Workout plan updated successfully"
        )
    }

# Endpoint to delete a workout plan. Accessible by members and trainers.
@router.delete("/workout-plans/{workout_id}")
def delete_workout_plan(

    workout_id: int,

    current_user = Depends(
        allow_roles(["member", "trainer"])
    ),

    db: Session = Depends(get_db)
):

    workout = db.query(
        WorkoutPlan
    ).filter(
        WorkoutPlan.id == workout_id
    ).first()

    if not workout:

        return {
            "message": "Workout plan not found"
        }

    db.delete(workout)

    db.commit()

    return {
        "message": (
            "Workout plan deleted successfully"
        )
    }