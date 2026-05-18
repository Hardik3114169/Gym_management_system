# pyrefly: ignore [missing-import]
from fastapi import APIRouter

# pyrefly: ignore [missing-import]
from fastapi.responses import StreamingResponse

from services.chatbot_service import (
    chatbot_stream_response
)

router = APIRouter()


@router.get("/chatbot-stream")

def chatbot_stream(message: str):

    return StreamingResponse(

        chatbot_stream_response(message),

        media_type="text/plain"
    )