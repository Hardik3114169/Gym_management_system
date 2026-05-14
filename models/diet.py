
# pyrefly: ignore [missing-import]
from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey
)

from data.base import Base


class DietPlan(Base):

    __tablename__ = "diet_plans"

    id = Column(Integer, primary_key=True)

    member_id = Column(
        Integer,
        ForeignKey("members.id")
    )

    goal = Column(String)

    daily_calories = Column(Integer)

    meal_plan = Column(String)