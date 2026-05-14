# pyrefly: ignore [missing-import]
from fastapi import APIRouter

# pyrefly: ignore [missing-import]
from fastapi import Depends, HTTPException


# pyrefly: ignore [missing-import]
from fastapi.security import OAuth2PasswordRequestForm

# pyrefly: ignore [missing-import]
from sqlalchemy.orm import Session

from schemas.auth_schema import RegisterSchema

from utils.security import hash_password

from data.dependencies import get_db

from models.user import User

from utils.security import verify_password

from utils.jwt_handler import create_access_token




router = APIRouter()


@router.post("/register")
def register(

    user: RegisterSchema,

    db: Session = Depends(get_db)
):

    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing_user:

        return {
            "message": "Email already exists"
        }

    hashed_password = hash_password(
        user.password
    )

    new_user = User(

        email=user.email,

        password=hashed_password,

        role=user.role
    )

    db.add(new_user)

    db.commit()

    return {
        "message": "User registered successfully"
    }


@router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    db_user = db.query(User).filter(
        User.email == form_data.username
    ).first()

    if not db_user:
        raise HTTPException(
            status_code=401,
            detail="Invalid email"
        )

    if not verify_password(
        form_data.password,
        db_user.password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )

    token = create_access_token({
        "user_id": db_user.id,
        "role": db_user.role
    })

    return {
        "access_token": token,
        "token_type": "bearer"
    }