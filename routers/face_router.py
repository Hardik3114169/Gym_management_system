import os

# pyrefly: ignore [missing-import]
from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Depends
)

# pyrefly: ignore [missing-import]
from sqlalchemy.orm import Session

from data.dependencies import get_db

from models.member import Member

try:
    # pyrefly: ignore [missing-import]
    from deepface import DeepFace
except ImportError:
    DeepFace = None
    print("Warning: DeepFace is not installed. Face attendance will not work.")

from models.attendance import Attendance

from datetime import datetime


router = APIRouter()


FACE_FOLDER = "member_faces"


os.makedirs(
    FACE_FOLDER,
    exist_ok=True
)

@router.post("/register-face/{member_id}")
def register_face(

    member_id: int,

    file: UploadFile = File(...),

    db: Session = Depends(get_db)
):

    member = db.query(Member).filter(
        Member.id == member_id
    ).first()

    if not member:

        return {
            "message": "Member not found"
        }

    file_path = (
        f"{FACE_FOLDER}/"
        f"member_{member_id}.jpg"
    )

    with open(file_path, "wb") as image:

        image.write(file.file.read())

    member.face_image = file_path

    db.commit()

    return {

        "message":
        "Face registered successfully"
    }


@router.post("/face-attendance")
def face_attendance(

    file: UploadFile = File(...),

    db: Session = Depends(get_db)
):

    temp_path = (
        "member_faces/temp.jpg"
    )

    with open(temp_path, "wb") as image:

        image.write(file.file.read())


    members = db.query(Member).all()


    for member in members:

        if not member.face_image:

            continue

        if DeepFace is None:
            return {
                "message": "Face recognition service is not available (DeepFace not installed)"
            }

        try:

            result = DeepFace.verify(

                img1_path=temp_path,

                img2_path=member.face_image,

                enforce_detection=False
            )

            if result["verified"]:


                attendance = Attendance(

                    member_id=member.id,

                    date=datetime.now().date(),

                    check_in_time=datetime.now()
                )

                db.add(attendance)

                db.commit()

                return {

                    "message":
                    "Attendance marked",

                    "member":
                    member.name
                }

        except Exception as e:
            print(f"Error during face verification for member {member.id}: {e}")
            continue


    return {

        "message":
        "Face not recognized"
    }