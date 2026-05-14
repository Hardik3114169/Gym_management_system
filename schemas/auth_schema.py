# pyrefly: ignore [missing-import]
from pydantic import BaseModel


class RegisterSchema(BaseModel):

    email: str

    password: str

    role: str

class LoginSchema(BaseModel):

    email: str

    password: str