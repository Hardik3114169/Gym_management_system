# pyrefly: ignore [missing-import]
from sqlalchemy import create_engine
# pyrefly: ignore [missing-import]
from sqlalchemy.orm import sessionmaker 


DATABASE_URL = (
    "postgresql://postgres:4545@localhost:5432/gym_management"
)


engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False, #Changes are NOT automatically saved to the database.
    autoflush=False,  #Session does NOT automatically send temporary changes to database before queries.
    bind=engine #Connect this Session to a specific database engine.
)