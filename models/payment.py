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


class Payment(Base):

    __tablename__ = "payments"

    id = Column(Integer, primary_key=True)

    member_id = Column(

        Integer,

        ForeignKey("members.id")
    )

    amount = Column(Float)

    payment_method = Column(String)

    payment_date = Column(DateTime)

    status = Column(String)