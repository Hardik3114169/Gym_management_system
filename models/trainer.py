# File Use: This file defines the Trainer model for the database.
# It represents the trainers table where gym trainer details are stored.

# pyrefly: ignore [missing-import]
from sqlalchemy import (
    Column,
    Integer,
    String
)

from data.base import Base

# This class represents a Gym Trainer in the database.
class Trainer(Base):

    __tablename__ = "trainers"

    id = Column(Integer, primary_key=True) # Unique ID for each trainer

    name = Column(String, nullable=False) # Trainer's full name

    phone = Column(String) # Trainer's phone number
    email = Column(String, unique=True, nullable=True) # Trainer's email address
    specialization = Column(String) # Trainer's area of expertise (e.g., Yoga, Cardio)