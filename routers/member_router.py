# File Use: This file defines the routes for managing members.
# It allows creating, reading, updating, and deleting members, as well as face attendance.

# pyrefly: ignore [missing-import]
from fastapi import APIRouter, Depends, UploadFile, File, Form, HTTPException

# pyrefly: ignore [missing-import]
from utils.qr_generator import generate_qr, get_local_ip

import base64

# pyrefly: ignore [missing-import]
import face_recognition

import os

# pyrefly: ignore [missing-import]
import cv2

# pyrefly: ignore [missing-import]
import numpy as np

from sqlalchemy.orm import Session

# pyrefly: ignore [missing-import]
from data.dependencies import get_db

# pyrefly: ignore [missing-import]
from models.member import Member

# pyrefly: ignore [missing-import]
from models.membership import MembershipPlan

from models.user import User
from models.trainer import Trainer
from models.attendance import Attendance
from utils.security import hash_password

from datetime import datetime, date, timedelta




router = APIRouter()

# Endpoint to get all members.
@router.get("/members")
def get_members(
    db: Session = Depends(get_db)
):

    members = db.query(Member).all()

    return members

# Endpoint to mark attendance using face recognition.
@router.post("/face-attendance")

def face_attendance(data: dict, db: Session = Depends(get_db)):

    image_data = data["image"]


    # remove base64 header

    image_data = image_data.split(",")[1]


    image_bytes = base64.b64decode(image_data)


    np_arr = np.frombuffer(
        image_bytes,
        np.uint8
    )


    img = cv2.imdecode(
        np_arr,
        cv2.IMREAD_COLOR
    )


    unknown_encodings = face_recognition.face_encodings(img)


    if len(unknown_encodings) == 0:

        return {
            "message": "No face detected"
        }


    unknown_face = unknown_encodings[0]


    known_faces_dir = "member_faces"
    os.makedirs(known_faces_dir, exist_ok=True)


    for file in os.listdir(known_faces_dir):

        path = os.path.join(
            known_faces_dir,
            file
        )


        known_image = face_recognition.load_image_file(path)

        known_encodings = face_recognition.face_encodings(known_image)

        if len(known_encodings) == 0:

            continue

        known_encoding = known_encodings[0]

        matches = face_recognition.compare_faces(

            [known_encoding],

            unknown_face
        )


        if matches[0]:

            filename = file.split(".")[0]  # e.g. "5" or "member_1"

            # Handle both "5.jpg" and "member_1.jpg" formats
            if filename.startswith("member_"):
                member_id = int(filename.replace("member_", ""))
            else:
                member_id = int(filename)

            # Check if attendance already marked today
            existing = db.query(Attendance).filter(
                Attendance.member_id == member_id,
                Attendance.date == date.today()
            ).first()

            if existing:
                # Already checked in - perform checkout if not done yet
                if not existing.check_out_time:
                    existing.check_out_time = datetime.now()
                    db.commit()
                    return {
                        "message": f"Checkout successful for member {member_id}"
                    }
                else:
                    return {
                        "message": f"Already checked in and out today for member {member_id}"
                    }

            # No record today - perform check-in
            attendance = Attendance(
                member_id=member_id,
                date=date.today(),
                check_in_time=datetime.now()
            )

            db.add(attendance)
            db.commit()

            return {
                "message": f"Attendance marked successfully for member {member_id}"
            }


    return {

        "message": "Face not recognized"
    }

# Endpoint to create a new member or trainer.
@router.post("/members")
async def create_member(
    name: str = Form(...),
    age: int = Form(...),
    phone: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    role: str = Form(...),
    trainer_name: str = Form(None),
    membership_plan_name: str = Form(None),
    membership_start_date: str = Form(None),
    payment_amount: str = Form(None),
    payment_method: str = Form(None),
    face_image: UploadFile = File(None),
    db: Session = Depends(get_db)
):

    # Create User record first
    existing_user = db.query(User).filter(User.email == email).first()
    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    hashed_password = hash_password(password)
    new_user = User(
        email=email,
        password=hashed_password,
        role=role
    )
    db.add(new_user)
    db.commit()

    if role == "member":
        # Parse start date
        start_date = None
        if membership_start_date:
            try:
                start_date = datetime.strptime(membership_start_date, "%Y-%m-%d").date()
            except Exception:
                start_date = date.today()
        else:
            start_date = date.today()

        # Calculate end date based on membership plan duration
        end_date = None
        if membership_plan_name:
            plan = db.query(MembershipPlan).filter(
                MembershipPlan.plan_name == membership_plan_name
            ).first()
            if plan:
                end_date = start_date + timedelta(days=plan.duration_months * 30)

        member = Member(
            name=name,
            age=age,
            phone=phone,
            email=email,
            trainer_name=trainer_name,
            membership_plan_name=membership_plan_name,
            membership_start_date=start_date,
            membership_end_date=end_date,
            payment_amount=payment_amount,
            payment_method=payment_method,
            face_image=None
        )

        db.add(member)
        db.commit()
        db.refresh(member)

        if face_image:
            os.makedirs("member_faces", exist_ok=True)
            face_path = f"member_faces/{member.id}.jpg"
            with open(face_path, "wb") as file:
                file.write(await face_image.read())
            member.face_image = face_path
            
        qr_path = generate_qr(member.id)
        local_ip = get_local_ip()
        member.qr_code = f"http://{local_ip}:8000/{qr_path}"
        db.commit()

        return member

    elif role == "trainer":
        trainer = Trainer(
            name=name,
            phone=phone,
            email=email,
            specialization=""
        )
        db.add(trainer)
        db.commit()
        db.refresh(trainer)

        return trainer

# Endpoint to update a member's information.
@router.put("/members/{member_id}")
def update_member(

    member_id: int,

    data: dict,

    db: Session = Depends(get_db)
):

    member = db.query(Member).filter(
        Member.id == member_id
    ).first()


    if not member:

        return {
            "message": "Member not found"
        }


    member.name = data.get("name", member.name)
    member.age = int(data.get("age", member.age))
    member.phone = data.get("phone", member.phone)
    member.trainer_name = data.get("trainer_name", member.trainer_name)
    member.membership_plan_name = data.get("membership_plan_name", member.membership_plan_name)
    member.payment_amount = data.get("payment_amount", member.payment_amount)
    member.payment_method = data.get("payment_method", member.payment_method)

    # Re-calculate membership start and end date if updated
    start_date_str = data.get("membership_start_date")
    if start_date_str:
        try:
            start_date = datetime.strptime(start_date_str, "%Y-%m-%d").date()
            member.membership_start_date = start_date
            
            # Recalculate end date
            if member.membership_plan_name:
                plan = db.query(MembershipPlan).filter(
                    MembershipPlan.plan_name == member.membership_plan_name
                ).first()
                if plan:
                    member.membership_end_date = start_date + timedelta(days=plan.duration_months * 30)
        except Exception:
            pass

    db.commit()

    return {
        "message": "Member updated"
    }

# Endpoint to delete a member.
@router.delete("/members/{member_id}")
def delete_member(

    member_id: int,

    db: Session = Depends(get_db)
):

    member = db.query(Member).filter(
        Member.id == member_id
    ).first()


    if member is None:

        return {
            "message": "Member not found"
        }


    try:

        db.delete(member)

        db.commit()

        return {
            "message": "Member deleted successfully"
        }

    except Exception as e:

        db.rollback()

        return {
            "message": str(e)
        }