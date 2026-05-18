# File Use: This file defines the Notification model for the database.
# It represents the notifications table where system messages for users are stored.

# pyrefly: ignore [missing-import]
from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean
)

from data.base import Base

# This class represents a Notification in the database.
class Notification(Base):

    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True) # Unique ID for each notification

    message = Column(String) # The message content

    is_read = Column(Boolean, default=False) # Status of the notification (Read or Unread)