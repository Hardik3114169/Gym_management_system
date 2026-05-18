# File Use: This file creates the base class for all database models.
# All our database models (like Member, Trainer, etc.) will inherit from this Base.

# pyrefly: ignore [missing-import]
from sqlalchemy.orm import declarative_base

# This creates the base class for our database models.
Base = declarative_base()