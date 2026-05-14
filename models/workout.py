
# pyrefly: ignore [missing-import]
from sqlalchemy import (

    Column,

    Integer,

    String,

    ForeignKey
)

from data.base import Base


class WorkoutPlan(Base):

    __tablename__ = "workout_plans"

    id = Column(Integer, primary_key=True)

    member_id = Column(

        Integer,

        ForeignKey("members.id")
    )

    trainer_name = Column(String)

    goal = Column(String)

    schedule = Column(String)