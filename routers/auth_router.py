# File Use: This file defines the authentication routes (register, login, etc.) for the application.

# pyrefly: ignore [missing-import]
from models import user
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
from data.auth_dependencies import admin_only, get_current_user

from models.user import User
from models.member import Member
from models.trainer import Trainer

from utils.security import verify_password

from utils.jwt_handler import create_access_token




router = APIRouter()


# Endpoint to register a new user. Only admins can register new users.
@router.post("/register")
def register(
    user: RegisterSchema,
    db: Session = Depends(get_db),
    current_user = Depends(admin_only)
):

    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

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


# Endpoint to log in a user. Returns a JWT access token.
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

    access_token = create_access_token(

        data={
            "sub": db_user.email,
            "role": db_user.role
        }
    )

    return {
    "access_token": access_token,
    "token_type": "bearer",
    "role": db_user.role
}

# Endpoint to get the current user's profile information based on the JWT token.
@router.get("/me")
def get_me(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    email = current_user["sub"]
    role = current_user["role"]
    
    if role == "member":
        member = db.query(Member).filter(Member.email == email).first()
        if member:
            return {"name": member.name, "email": email, "role": role}
    elif role == "trainer":
        trainer = db.query(Trainer).filter(Trainer.email == email).first()
        if trainer:
            return {"name": trainer.name, "email": email, "role": role}
            
    return {"name": "Admin", "email": email, "role": role}