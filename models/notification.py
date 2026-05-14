# pyrefly: ignore [missing-import]
from sqlalchemy import (

    Column,

    Integer,

    String,

    Boolean
)

from data.base import Base


class Notification(Base):

    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True)

    message = Column(String)

    is_read = Column(Boolean, default=False)