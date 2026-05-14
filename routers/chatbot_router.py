# pyrefly: ignore [missing-import]
from fastapi import APIRouter

from services.chatbot_service import (
    chatbot_response
)


router = APIRouter()

@router.get("/chatbot")
def chatbot(message: str):

    response = chatbot_response(message)

    return {

        "user_message": message,

        "bot_response": response
    }