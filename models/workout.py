
# File Use: This file defines the WorkoutPlan model for the database.
# It represents the workout_plans table where exercise schedules are stored.

# pyrefly: ignore [missing-import]
from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey
)

from data.base import Base

# This class represents a Workout Plan in the database.
class WorkoutPlan(Base):

    __tablename__ = "workout_plans"

    id = Column(Integer, primary_key=True) # Unique ID for each workout plan

    member_id = Column(
        Integer,
        ForeignKey("members.id")
    ) # Link to the member (Foreign Key)

    trainer_name = Column(String) # Name of the trainer who assigned the plan

    goal = Column(String) # Fitness goal (e.g., Build Muscle, Lose Weight)

    schedule = Column(String) # Details of the workout schedule (e.g., Mon: Chest, Tue: Back)