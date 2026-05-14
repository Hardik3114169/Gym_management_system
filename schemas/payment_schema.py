# pyrefly: ignore [missing-import]
from pydantic import BaseModel


class PaymentCreate(BaseModel):

    member_id: int

    amount: float

    payment_method: str