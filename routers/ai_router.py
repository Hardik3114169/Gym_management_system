# pyrefly: ignore [missing-import]
from fastapi import APIRouter

from services.ai_recommendation_service import (

    get_workout_recommendation,

    get_diet_recommendation
)


router = APIRouter()

@router.get("/ai-workout")
def ai_workout(

    goal: str,

    experience: str
):

    workout = get_workout_recommendation(

        goal,

        experience
    )

    return {

        "recommended_workout":
        workout
    }

@router.get("/ai-diet")
def ai_diet(goal: str):

    diet = get_diet_recommendation(goal)

    return {

        "recommended_diet":
        diet
    }