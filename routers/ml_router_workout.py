# pyrefly: ignore [missing-import]
from fastapi import APIRouter

from services.ml_workout_service import (
    predict_workout
)


router = APIRouter()

@router.get("/ml-workout")
def ml_workout(

    age: int,

    bmi: float,

    goal: str
):

    result = predict_workout(

        age,

        bmi,

        goal
    )

    return {

        "recommended_workout":
        result
    }