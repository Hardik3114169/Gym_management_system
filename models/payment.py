# File Use: This file defines the Payment model for the database.
# It represents the payments table where member payments are recorded.

# pyrefly: ignore [missing-import]
from sqlalchemy import (
    Column,
    Integer,
    Float,
    String,
    DateTime,
    ForeignKey
)

from datetime import datetime

from data.base import Base

# This class represents a Payment record in the database.
class Payment(Base):

    __tablename__ = "payments"

    id = Column(Integer, primary_key=True) # Unique ID for each payment

    member_id = Column(
        Integer,
        ForeignKey("members.id")
    ) # Link to the member who made the payment (Foreign Key)

    amount = Column(Float) # Amount paid

    payment_method = Column(String) # Method used for payment (e.g., cash, card)

    payment_date = Column(DateTime) # Date and time of payment

    status = Column(String) # Status of payment (e.g., Success, Pending)