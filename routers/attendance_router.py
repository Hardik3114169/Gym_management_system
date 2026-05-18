# File Use: This file defines the routes for managing attendance.
# It allows marking attendance, viewing history, and scanning QR codes.

# pyrefly: ignore [missing-import]
from fastapi import APIRouter, Depends, HTTPException
# pyrefly: ignore [missing-import]
from fastapi.responses import HTMLResponse

# pyrefly: ignore [missing-import]
from sqlalchemy.orm import Session

from datetime import datetime, date

from data.dependencies import get_db

from models.attendance import Attendance

from models.member import Member
from models.trainer import Trainer

from schemas.attendance_schema import (
    AttendanceCreate
)

from data.auth_dependencies import (
    allow_roles
)


router = APIRouter()

# Endpoint to get all attendance records. Accessible by members, admins, and trainers.
@router.get("/attendance")
def get_attendance(

    db: Session = Depends(get_db),

    current_user = Depends(
        allow_roles(["member", "admin", "trainer"])
    )
):

    attendance_records = db.query(
        Attendance
    ).all()

    return attendance_records

# Endpoint to mark attendance manually. Accessible by members, admins, and trainers.
@router.post("/attendance")
def mark_attendance(

    attendance: AttendanceCreate,

    current_user = Depends(
        allow_roles(["member", "admin", "trainer"])
    ),

    db: Session = Depends(get_db)
):

    if attendance.member_id:
        # Check member exists
        member = db.query(Member).filter(Member.id == attendance.member_id).first()
        if not member:
            return {"message": "Member not found"}

        # Check for existing attendance today
        if db.query(Attendance).filter(
            Attendance.member_id == attendance.member_id,
            Attendance.date == date.today()
        ).first():
            return {"message": "Attendance already marked for today"}

        new_attendance = Attendance(
            member_id=attendance.member_id,
            date=datetime.now().date(),
            check_in_time=datetime.now()
        )
        db.add(new_attendance)
        db.commit()
        db.refresh(new_attendance)
        return {
            "message": "Attendance marked successfully for member",
            "attendance_id": new_attendance.id
        }

    elif attendance.trainer_id:
        # Check trainer exists
        trainer = db.query(Trainer).filter(Trainer.id == attendance.trainer_id).first()
        if not trainer:
            return {"message": "Trainer not found"}

        # Check for existing attendance today
        if db.query(Attendance).filter(
            Attendance.trainer_id == attendance.trainer_id,
            Attendance.date == date.today()
        ).first():
            return {"message": "Attendance already marked for today"}

        new_attendance = Attendance(
            trainer_id=attendance.trainer_id,
            date=datetime.now().date(),
            check_in_time=datetime.now()
        )
        db.add(new_attendance)
        db.commit()
        db.refresh(new_attendance)
        return {
            "message": "Attendance marked successfully for trainer",
            "attendance_id": new_attendance.id
        }

    return {"message": "No ID provided"}

# Endpoint to update attendance (check-out). Only accessible by admins.
@router.put("/attendance/{attendance_id}")
def update_attendance(

    attendance_id: int,

    current_user = Depends(
        allow_roles(["admin"])
    ),

    db: Session = Depends(get_db)
):

    attendance = db.query(
        Attendance
    ).filter(
        Attendance.id == attendance_id
    ).first()

    if not attendance:

        return {
            "message": "Attendance record not found"
        }

    attendance.check_out_time = datetime.now()

    db.commit()

    return {
        "message": "Check-out updated successfully"
    }

# Endpoint to delete an attendance record. Only accessible by admins.
@router.delete("/attendance/{attendance_id}")
def delete_attendance(

    attendance_id: int,

    current_user = Depends(
        allow_roles(["admin"])
    ),

    db: Session = Depends(get_db)
):

    attendance = db.query(
        Attendance
    ).filter(
        Attendance.id == attendance_id
    ).first()

    if not attendance:

        return {
            "message": "Attendance not found"
        }

    db.delete(attendance)

    db.commit()

    return {
        "message": "Attendance deleted successfully"
    }

# Endpoint called when a member scans their QR code.
# It marks check-in or check-out and returns a styled HTML page response.
@router.get("/scan-attendance/{member_id}")
def scan_attendance(

    member_id: int,

    db: Session = Depends(get_db)
):

    member = db.query(Member).filter(
        Member.id == member_id
    ).first()

    if not member:

        raise HTTPException(

            status_code=404,

            detail="Member not found"
        )

    # Check for existing attendance today
    existing_attendance = db.query(
        Attendance
    ).filter(
        Attendance.member_id == member_id,
        Attendance.date == date.today()
    ).first()

    if existing_attendance:
        # If already checked in but not checked out, perform checkout
        if not existing_attendance.check_out_time:
            existing_attendance.check_out_time = datetime.now()
            db.commit()
            
            html_content = f"""
            <!DOCTYPE html>
            <html>
            <head>
                <title>Checkout Successful</title>
                <meta name="viewport" content="width=device-width, initial-scale=1">
                <style>
                    body {{
                        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                        background: linear-gradient(135deg, #e67e22 0%, #d35400 100%);
                        color: white;
                        display: flex;
                        flex-direction: column;
                        align-items: center;
                        justify-content: center;
                        height: 100vh;
                        margin: 0;
                    }}
                    .card {{
                        background: rgba(255, 255, 255, 0.1);
                        backdrop-filter: blur(10px);
                        padding: 2rem;
                        border-radius: 20px;
                        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
                        text-align: center;
                        border: 1px solid rgba(255, 255, 255, 0.18);
                        max-width: 80%;
                    }}
                    .icon {{
                        font-size: 4rem;
                        color: #fff;
                        margin-bottom: 1rem;
                    }}
                    h1 {{ margin: 0; font-size: 1.5rem; }}
                    p {{ color: #eee; margin-top: 0.5rem; }}
                    .time {{ font-weight: bold; margin-top: 1rem; font-size: 1.2rem; }}
                </style>
            </head>
            <body>
                <div class="card">
                    <div class="icon">👋</div>
                    <h1>Checkout Successful!</h1>
                    <p>See you next time, <strong>{member.name}</strong>!</p>
                    <div class="time">{datetime.now().strftime("%I:%M %p")}</div>
                    <p>Great session! Keep it up.</p>
                </div>
            </body>
            </html>
            """
            return HTMLResponse(content=html_content)
        
        else:
            # Already checked out
            html_content = f"""
            <!DOCTYPE html>
            <html>
            <head>
                <title>Already Checked Out</title>
                <meta name="viewport" content="width=device-width, initial-scale=1">
                <style>
                    body {{
                        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                        background: #2c3e50;
                        color: white;
                        display: flex;
                        flex-direction: column;
                        align-items: center;
                        justify-content: center;
                        height: 100vh;
                        margin: 0;
                    }}
                    .card {{
                        background: rgba(255, 255, 255, 0.1);
                        padding: 2rem;
                        border-radius: 20px;
                        text-align: center;
                    }}
                    .icon {{ font-size: 4rem; color: #f1c40f; margin-bottom: 1rem; }}
                </style>
            </head>
            <body>
                <div class="card">
                    <div class="icon">ℹ️</div>
                    <h1>Session Finished</h1>
                    <p>Hello <strong>{member.name}</strong>, you have already checked out for today.</p>
                </div>
            </body>
            </html>
            """
            return HTMLResponse(content=html_content)

    # If no attendance record today, perform check-in
    attendance = Attendance(
        member_id=member_id,
        date=date.today(),
        check_in_time=datetime.now()
    )

    db.add(attendance)
    db.commit()

    # Return Check-in HTML response
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Attendance Marked</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
            body {{
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
                color: white;
                display: flex;
                flex-direction: column;
                align-items: center;
                justify-content: center;
                height: 100vh;
                margin: 0;
            }}
            .card {{
                background: rgba(255, 255, 255, 0.1);
                backdrop-filter: blur(10px);
                padding: 2rem;
                border-radius: 20px;
                box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
                text-align: center;
                border: 1px solid rgba(255, 255, 255, 0.18);
                max-width: 80%;
            }}
            .icon {{ font-size: 4rem; color: #4CAF50; margin-bottom: 1rem; }}
            h1 {{ margin: 0; font-size: 1.5rem; }}
            p {{ color: #ccc; margin-top: 0.5rem; }}
            .time {{ font-weight: bold; color: #fff; margin-top: 1rem; font-size: 1.2rem; }}
        </style>
    </head>
    <body>
        <div class="card">
            <div class="icon">✓</div>
            <h1>Check-in Marked!</h1>
            <p>Welcome back, <strong>{member.name}</strong>!</p>
            <div class="time">{datetime.now().strftime("%I:%M %p")}</div>
            <p>Stay strong and keep pushing!</p>
        </div>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)


