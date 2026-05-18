# File Use: This file defines the router for face recognition.
# It handles marking attendance via face recognition.

# pyrefly: ignore [missing-import]
from fastapi import APIRouter

import base64

# pyrefly: ignore [missing-import]
import face_recognition

import os

# pyrefly: ignore [missing-import]
import cv2

# pyrefly: ignore [missing-import]
import numpy as np


router = APIRouter()


# Endpoint to mark attendance using face recognition.
@router.post("/face-attendance")

def face_attendance(data: dict):

    image_data = data["image"]


    # remove base64 header

    image_data = image_data.split(",")[1]


    image_bytes = base64.b64decode(
        image_data
    )


    np_arr = np.frombuffer(
        image_bytes,
        np.uint8
    )


    img = cv2.imdecode(
        np_arr,
        cv2.IMREAD_COLOR
    )


    unknown_encodings = (
        face_recognition.face_encodings(img)
    )


    if len(unknown_encodings) == 0:

        return {

            "message": "No face detected"
        }


    unknown_face = unknown_encodings[0]


    known_faces_dir = "uploads/faces"


    for file in os.listdir(known_faces_dir):

        path = os.path.join(
            known_faces_dir,
            file
        )


        known_image = (
            face_recognition.load_image_file(path)
        )


        known_encodings = (
            face_recognition.face_encodings(
                known_image
            )
        )


        if len(known_encodings) == 0:
            continue


        known_face = known_encodings[0]


        matches = (
            face_recognition.compare_faces(

                [known_face],

                unknown_face
            )
        )


        if matches[0]:

            member_id = int(
                file.split(".")[0]
            )


            return {

                "message":
                f"Attendance marked for member {member_id}"
            }


    return {

        "message": "Face not recognized"
    }