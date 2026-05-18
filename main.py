# pyrefly: ignore [missing-import]
from fastapi import FastAPI

from routers.member_router import router as member_router
from routers.trainer_router import router as trainer_router
from routers.attendance_router import router as attendance_router
from routers.diet_router import router as diet_router
from routers.membership_router import router as membership_router
from routers.payment_router import router as payment_router
from routers.workout_router import router as workout_router
from utils.membership_checker import check_membership_expiry
from routers.notification_router import (
    router as notification_router
)
from routers.auth_router import router as auth_router

from data.base import Base
from data.connection import engine, SessionLocal



from routers.chatbot_router import (
    router as chatbot_router
)

from routers.face_router import (
    router as face_router
)
from routers.dashboard_router import (
    router as dashboard_router
)
# pyrefly: ignore [missing-import]
from fastapi.middleware.cors import CORSMiddleware

# pyrefly: ignore [missing-import]
from fastapi.staticfiles import StaticFiles

# pyrefly: ignore [missing-import]
from fastapi.responses import FileResponse






app = FastAPI() #creating object

app.mount(

    "/member_qr",

    StaticFiles(directory="member_qr"),

    name="member_qr"
)

import os
os.makedirs("qrcodes", exist_ok=True)

app.mount(

    "/qrcodes",

    StaticFiles(directory="qrcodes"),

    name="qrcodes"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)




# Create tables in the database
Base.metadata.create_all(bind=engine)

# Include all routers
app.include_router(member_router)
app.include_router(trainer_router)
app.include_router(attendance_router)
app.include_router(diet_router)
app.include_router(membership_router)
app.include_router(payment_router)
app.include_router(workout_router)
app.include_router(notification_router)
app.include_router(auth_router)

app.include_router(chatbot_router)
app.include_router(face_router)
app.include_router(dashboard_router)

app.mount(

    "/assets",

    StaticFiles(
        directory="frontend/dist/assets"
    ),

    name="assets"
)


@app.get("/{full_path:path}")
async def serve_frontend(full_path: str):

    return FileResponse(
        "frontend/dist/index.html"
    )
