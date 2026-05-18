
# File Use: This file defines the MembershipPlan model for the database.
# It represents the membership_plans table where different gym plans are defined.

# pyrefly: ignore [missing-import]
from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    ForeignKey,
    Date
)

from data.base import Base

# This class represents a Membership Plan in the database.
class MembershipPlan(Base):

    __tablename__ = "membership_plans"

    id = Column(Integer, primary_key=True) # Unique ID for each membership plan

    plan_name = Column(String, nullable=False) # Name of the plan (e.g., Monthly, Yearly)

    duration_months = Column(Integer) # How many months the plan lasts

    price = Column(Float) # Cost of the plan

    membership_plan_id = Column(
        Integer,
        ForeignKey("membership_plans.id")
    ) # Optional link to another plan (self-reference)
    
    membership_start_date = Column(Date) # Start date if the plan is a limited time offer
    
    membership_end_date = Column(Date) # End date if the plan is a limited time offer