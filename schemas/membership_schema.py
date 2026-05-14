# pyrefly: ignore [missing-import]
from pydantic import BaseModel


class MembershipPlanCreate(BaseModel):

    plan_name: str

    duration_months: int

    price: float