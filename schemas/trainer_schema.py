# pyrefly: ignore [missing-import]
from pydantic import BaseModel


class TrainerCreate(BaseModel):

    name: str

    phone: str

    specialization: str