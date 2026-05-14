
# pyrefly: ignore [missing-import]
from fastapi import APIRouter, Depends, HTTPException

from schemas.member_schema import MemberCreate

# pyrefly: ignore [missing-import]
from sqlalchemy.orm import Session

# pyrefly: ignore [missing-import]
from data.dependencies import get_db

# pyrefly: ignore [missing-import]
from models.member import Member
from models.trainer import Trainer
from models.membership import MembershipPlan

# pyrefly: ignore [missing-import]
from data.auth_dependencies import allow_roles

from dateutil.relativedelta import (
    relativedelta
)
from models.payment import Payment

from datetime import datetime

from utils.qr_generator import (
    generate_qr
)




router = APIRouter()


#View Members
@router.get("/members")
def get_members(

    current_user = Depends(
        allow_roles(["admin"])
    ),

    db: Session = Depends(get_db)
):

    members = db.query(Member).all()

    return members


#Add Member
@router.post("/members")
def add_member(

    member: MemberCreate,

    db: Session = Depends(get_db)
):

    # Check trainer exists

    trainer = db.query(Trainer).filter(
        Trainer.name == member.trainer_name
    ).first()

    if not trainer:

        raise HTTPException(

            status_code=404,

            detail="Trainer not found"
        )

    # Check membership exists

    membership_plan = db.query(
        MembershipPlan
    ).filter(
        MembershipPlan.plan_name ==
        member.membership_plan_name
    ).first()

    if not membership_plan:

        raise HTTPException(

            status_code=404,

            detail="Membership plan not found"
        )

    # Check duplicate phone

    existing_member = db.query(Member).filter(
        Member.phone == member.phone
    ).first()

    if existing_member:

        raise HTTPException(

            status_code=400,

            detail="Phone already exists"
        )

    # Calculate expiry date

    end_date = (

        member.membership_start_date

        +

        relativedelta(
            months=membership_plan.duration_months
        )
    )

    # Create member

    new_member = Member(

        name=member.name,

        phone=member.phone,

        age=member.age,

        trainer_id=trainer.id,

        membership_plan_id=
            membership_plan.id,

        membership_start_date=
            member.membership_start_date,

        membership_end_date=end_date
    )

    db.add(new_member)

    db.commit()

    db.refresh(new_member)
    
    qr_path = generate_qr(new_member.id)

    # Create payment record
    payment = Payment(

        member_id=new_member.id,

        amount=member.payment_amount,

        payment_method=member.payment_method,

        payment_date=datetime.now(),

        status="Paid"
    )
    db.add(payment)

    db.commit()

    return {

        "message": "Member added successfully",

        "membership_expiry": end_date
    }


#Update Member 
@router.put("/members/{member_id}")
def update_member(

    member_id: int,

    updated_member: MemberCreate,

    current_user = Depends(
        allow_roles(["admin"])
    ),

    db: Session = Depends(get_db)
):

    member = db.query(Member).filter(
        Member.id == member_id
    ).first()

    if not member:

        return {
            "message": "Member not found"
        }

    member.name = updated_member.name

    member.phone = updated_member.phone

    member.age = updated_member.age

    db.commit()

    return {
        "message": "Member updated successfully"
    }

#Delete Member 
@router.delete("/members/{member_id}")
def delete_member(

    member_id: int,

    current_user = Depends(
        allow_roles(["admin"])
    ),

    db: Session = Depends(get_db)
):

    member = db.query(Member).filter(
        Member.id == member_id
    ).first()

    if not member:

        return {
            "message": "Member not found"
        }

    db.delete(member)

    db.commit()

    return {
        "message": "Member deleted successfully"
    }