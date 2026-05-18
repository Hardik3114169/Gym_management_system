# File Use: This file defines the User model for the database.
# It represents the users table where login credentials and roles are stored.

# pyrefly: ignore [missing-import]
from sqlalchemy import (
    Column,
    Integer,
    String
)

from data.base import Base

# This class represents a User in the database.
# It defines the columns in the "users" table.
class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True) # Unique ID for each user

    email = Column(
        String,
        unique=True,
        nullable=False
    ) # User's email address (must be unique)

    password = Column(String, nullable=False) # Hashed password for security

    role = Column(String, nullable=False) # Role of the user (e.g., admin, trainer, member)