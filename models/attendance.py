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


class Attendance(Base):

    __tablename__ = "attendance"

    id = Column(Integer, primary_key=True)

    member_id = Column(
        Integer,
        ForeignKey("members.id")
    )

    date = Column(Date)

    check_in_time = Column(DateTime, default=datetime.now)

    # check_out_time = Column(DateTime)

    check_out_time = Column(
        DateTime,
        nullable=True
    )