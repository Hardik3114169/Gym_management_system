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