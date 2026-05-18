# File Use: This file defines the router for handling notifications.
# It allows admins to fetch unread notifications.

# pyrefly: ignore [missing-import]
from fastapi import (

    APIRouter,

    Depends
)

# pyrefly: ignore [missing-import]
from sqlalchemy.orm import Session

from data.dependencies import get_db

from models.notification import (
    Notification
)

from data.auth_dependencies import (
    allow_roles
)


router = APIRouter()


# Endpoint to get all unread notifications. Only accessible by admins.
@router.get("/notifications")
def get_notifications(

    current_user = Depends(
        allow_roles(["admin"])
    ),

    db: Session = Depends(get_db)
):

    notifications = db.query(
        Notification
    ).filter(
        Notification.is_read == False
    ).all()

    return notifications