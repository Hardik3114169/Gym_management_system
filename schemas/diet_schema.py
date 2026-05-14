# pyrefly: ignore [missing-import]
from pydantic import BaseModel


class DietPlanCreate(BaseModel):

    member_id: int

    goal: str

    daily_calories: int

    meal_plan: str