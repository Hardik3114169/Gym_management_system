# pyrefly: ignore [missing-import]
from pydantic import BaseModel


class WorkoutPlanCreate(BaseModel):

    member_id: int

    trainer_name: str

    goal: str

    schedule: str