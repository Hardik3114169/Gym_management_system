# pyrefly: ignore [missing-import]
from pydantic import BaseModel

from datetime import date


class MemberCreate(BaseModel):

    name: str

    phone: str

    age: int

    trainer_name: str

    membership_plan_name: str

    membership_start_date: date

    payment_amount: float

    payment_method: str