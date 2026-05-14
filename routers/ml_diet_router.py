# pyrefly: ignore [missing-import]
from fastapi import APIRouter

from services.ml_diet_service import (
    predict_diet
)

router = APIRouter()

@router.get("/ml-diet")
def ml_diet(

    age: int,

    bmi: float,

    goal: str
):

    result = predict_diet(

        age,

        bmi,

        goal
    )

    return {

        "recommended_diet":
        result
    }