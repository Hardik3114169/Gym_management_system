# File Use: This file handles user authentication and role-based access control.
# It checks if a user is logged in and if they have the correct role (admin, trainer, member) to access a route.

# pyrefly: ignore [missing-import]
from fastapi import (
    Depends,
    HTTPException
)

# pyrefly: ignore [missing-import]
from fastapi.security import OAuth2PasswordBearer

from utils.jwt_handler import (
    verify_access_token
)


# This tells FastAPI how to get the login token from the request.
oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="login"
)


# This function checks if the user's token is valid and returns the user's information.
def get_current_user(
    token: str = Depends(oauth2_scheme)
):

    payload = verify_access_token(token)

    if not payload:

        raise HTTPException(

            status_code=401,

            detail="Invalid or expired token"
        )

    return payload


# This function ensures that only users with the "admin" role can access the route.
def admin_only(
    current_user = Depends(
        get_current_user
    )
):

    if current_user["role"] != "admin":

        raise HTTPException(

            status_code=403,

            detail="Admin access required"
        )

    return current_user


# This function ensures that only users with the "trainer" role can access the route.
def trainer_only(
    current_user = Depends(
        get_current_user
    )
):

    if current_user["role"] != "trainer":

        raise HTTPException(
            status_code=403,
            detail="Trainer access required"
        )

    return current_user

# This function ensures that only users with the "member" role can access the route.
def member_only(
    current_user = Depends(
        get_current_user
    )
):

    if current_user["role"] != "member":

        raise HTTPException(
            status_code=403,
            detail="Member access required"
        )

    return current_user


# This function allows multiple roles to access a route (e.g., both admin and trainer).
def allow_roles(allowed_roles: list):

    def role_checker(

        current_user = Depends(
            get_current_user
        )
    ):

        if current_user["role"] not in allowed_roles:

            raise HTTPException(

                status_code=403,

                detail="Access denied"
            )

        return current_user

    return role_checker