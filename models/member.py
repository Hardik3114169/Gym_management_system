# File Use: This file defines the Member model for the database.
# It represents the members table where gym member details are stored.

# pyrefly: ignore [missing-import]
from sqlalchemy import Column, Integer, String, Date, ForeignKey

from data.base import Base
# pyrefly: ignore [missing-import]
from sqlalchemy.orm import relationship


# This class represents a Gym Member in the database.
class Member(Base):

    __tablename__ = "members"

    id = Column(Integer, primary_key=True) # Unique ID for each member

    name = Column(String, nullable=False) # Member's full name

    phone = Column(String, unique=True, nullable=False) # Member's phone number (must be unique)
    email = Column(String, unique=True, nullable=True) # Member's email address
    age = Column(Integer) # Member's age

    trainer_name = Column(String, nullable=True) # Name of the assigned trainer

    membership_plan_name = Column(String, nullable=True) # Name of the active membership plan

    payment_amount = Column(String, nullable=True) # Amount paid for membership

    payment_method = Column(String, nullable=True) # Method used for payment (e.g., cash, card)

    trainer_id = Column(
        Integer,
        ForeignKey("trainers.id")
    ) # Link to the assigned trainer (Foreign Key)

    membership_plan_id = Column(
        Integer,
        ForeignKey("membership_plans.id")
    ) # Link to the membership plan (Foreign Key)

    membership_start_date = Column(Date) # Date when the membership started

    membership_end_date = Column(Date) # Date when the membership ends

    face_image = Column(
        String,
        nullable=True
    ) # Path to the member's face image for recognition

    trainer = relationship("Trainer") # Relationship to the Trainer model

    membership_plan = relationship("MembershipPlan") # Relationship to the MembershipPlan model

    payments = relationship("Payment") # Relationship to the Payment model

    qr_code = Column(
        String,
        nullable=True
    ) # URL to the member's QR code or data encoded in it
    