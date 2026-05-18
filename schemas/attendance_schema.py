# pyrefly: ignore [missing-import]
from pydantic import BaseModel 


class AttendanceCreate(BaseModel):
    member_id: int = None
    trainer_id: int = None