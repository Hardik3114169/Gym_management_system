# pyrefly: ignore [missing-import]
from sqlalchemy import (

    Column,

    Integer,

    String
)

from data.base import Base


class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True)

    email = Column(

        String,

        unique=True,

        nullable=False
    )

    password = Column(String, nullable=False)

    role = Column(String, nullable=False)