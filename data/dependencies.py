# File Use: This file provides a database session to FastAPI routes.
# It ensures that a session is opened when a request comes in and closed when it's done.

from data.connection import SessionLocal

# This function creates a new database session for a request.
# It "yields" the session to the route function, and closes it when the request is finished.
def get_db():

    db = SessionLocal()

    try:

        yield db

    finally:

        db.close()