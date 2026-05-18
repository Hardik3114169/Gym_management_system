# File Use: This file handles the database connection setup.
# It creates the engine and the session factory to interact with the PostgreSQL database.

# pyrefly: ignore [missing-import]
from sqlalchemy import create_engine
# pyrefly: ignore [missing-import]
from sqlalchemy.orm import sessionmaker 


import os

DATABASE_URL = os.environ.get(
    "DATABASE_URL",
    "postgresql://postgres:4545@localhost:5432/gym_management"
)

# This creates the engine that connects Python to the database.
engine = create_engine(DATABASE_URL)

# This creates a "factory" for making database sessions.
# A session is like a workspace where we do database operations.
SessionLocal = sessionmaker(
    autocommit=False, # We must manually save (commit) changes.
    autoflush=False,  # Don't send changes automatically before queries.
    bind=engine       # Link this session to our database engine.
)