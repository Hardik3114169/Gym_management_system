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


oauth2_scheme = OAuth2PasswordBearer(

    tokenUrl="login"
)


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