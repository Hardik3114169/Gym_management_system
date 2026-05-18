# File Use: This file defines the router for the AI chatbot.
# It handles streaming responses from the AI model.

from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from services.chatbot_service import chatbot_stream_response

router = APIRouter()

# This endpoint handles the chat stream.
# It takes a 'message' query parameter and returns a streaming response.
@router.get("/chatbot-stream")
def chatbot_stream(message: str):
    # We return a StreamingResponse which yields text chunks as they are generated.
    return StreamingResponse(
        chatbot_stream_response(message),
        media_type="text/plain"
    )