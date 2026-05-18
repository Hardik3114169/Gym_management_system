# File Use: This file defines the Attendance model for the database.
# It represents the attendance table where check-in and check-out times are stored.

# pyrefly: ignore [missing-import]
from sqlalchemy import (
    Column,
    Integer,
    Date,
    DateTime,
    ForeignKey
)

# pyrefly: ignore [missing-import]
from datetime import datetime

# pyrefly: ignore [missing-import]
from data.base import Base

# This class represents an Attendance record in the database.
class Attendance(Base):

    __tablename__ = "attendance"

    id = Column(Integer, primary_key=True) # Unique ID for each attendance record

    member_id = Column(
        Integer,
        ForeignKey("members.id")
    ) # Link to the member (Foreign Key)

    trainer_id = Column(
        Integer,
        ForeignKey("trainers.id"),
        nullable=True
    ) # Link to the trainer (Foreign Key)

    date = Column(Date) # Date of attendance

    check_in_time = Column(DateTime, default=datetime.now) # Time when the member checked in

    check_out_time = Column(
        DateTime,
        nullable=True
    ) # Time when the member checked out (can be empty)