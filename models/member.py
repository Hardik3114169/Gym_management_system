# pyrefly: ignore [missing-import]
from sqlalchemy import Column, Integer, String, Date, ForeignKey

from data.base import Base


class Member(Base):

    __tablename__ = "members"

    id = Column(Integer, primary_key=True)

    name = Column(String, nullable=False)

    phone = Column(String, unique=True, nullable=False)

    age = Column(Integer)

    trainer_id = Column(
        Integer,
        ForeignKey("trainers.id")
    )

    membership_plan_id = Column(
        Integer,
        ForeignKey("membership_plans.id")
    )

    membership_start_date = Column(Date)

    membership_end_date = Column(Date)

    face_image = Column(  #member face image path
        String,
        nullable=True
        )