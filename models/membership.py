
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


class MembershipPlan(Base):

    __tablename__ = "membership_plans"

    id = Column(Integer, primary_key=True)

    plan_name = Column(String, nullable=False)

    duration_months = Column(Integer)

    price = Column(Float)

    membership_plan_id = Column(
        Integer,
        ForeignKey("membership_plans.id")
    )
    membership_start_date = Column(Date)
    membership_end_date = Column(Date)