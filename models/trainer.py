# pyrefly: ignore [missing-import]
from sqlalchemy import (
    Column,
    Integer,
    String
)

from data.base import Base


class Trainer(Base):

    __tablename__ = "trainers"

    id = Column(Integer, primary_key=True)

    name = Column(String, nullable=False)

    phone = Column(String)

    specialization = Column(String)