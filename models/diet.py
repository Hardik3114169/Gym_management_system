
# File Use: This file defines the DietPlan model for the database.
# It represents the diet_plans table where meal plans and goals are stored.

# pyrefly: ignore [missing-import]
from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey
)

from data.base import Base

# This class represents a Diet Plan in the database.
class DietPlan(Base):

    __tablename__ = "diet_plans"

    id = Column(Integer, primary_key=True) # Unique ID for each diet plan

    member_id = Column(
        Integer,
        ForeignKey("members.id")
    ) # Link to the member (Foreign Key)

    goal = Column(String) # Fitness goal (e.g., Weight Loss, Muscle Gain)

    daily_calories = Column(Integer) # Target calories per day

    meal_plan = Column(String) # Details of the meal plan