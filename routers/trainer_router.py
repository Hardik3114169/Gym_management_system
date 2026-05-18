# File Use: This file defines the routes for managing trainers.
# It allows creating, reading, updating, and deleting trainers.

# pyrefly: ignore [missing-import]
from fastapi import APIRouter, Depends,HTTPException

# pyrefly: ignore [missing-import]
from sqlalchemy.orm import Session

# pyrefly: ignore [missing-import]
from data.dependencies import get_db

from models.trainer import Trainer

from schemas.trainer_schema import TrainerCreate

from data.auth_dependencies import allow_roles
from models.member import Member

router = APIRouter()

# Endpoint to get all trainers. Only accessible by admins.
@router.get("/trainers")
def get_trainers(
    current_user = Depends(
        allow_roles(["admin"])
    ),

    db: Session = Depends(get_db)
):

    trainers = db.query(Trainer).all()

    return trainers

# Endpoint to add a new trainer. Only accessible by admins.
@router.post("/trainers")
def add_trainer(

    trainer: TrainerCreate,

    current_user = Depends(
        allow_roles(["admin"])
    ),

    db: Session = Depends(get_db)
):

    new_trainer = Trainer(

        name=trainer.name,

        phone=trainer.phone,

        specialization=trainer.specialization
    )

    if db.query(Trainer).filter(
        Trainer.name == trainer.name
    ).first():
        return {
            "message": "Trainer already exists"
        }
    else:
        db.add(new_trainer)
        db.commit()
        db.refresh(new_trainer)
        return {
            "message": "Trainer added successfully",
            "trainer_id": new_trainer.id
        }

# Endpoint to update a trainer's information. Only accessible by admins.
@router.put("/trainers/{trainer_id}")
def update_trainer(

    trainer_id: int,

    updated_trainer: TrainerCreate,

    current_user = Depends(
        allow_roles(["admin"])
    ),

    db: Session = Depends(get_db)
):

    trainer = db.query(Trainer).filter(
        Trainer.id == trainer_id
    ).first()

    if not trainer:

        return {
            "message": "Trainer not found"
        }

    trainer.name = updated_trainer.name

    trainer.phone = updated_trainer.phone

    trainer.specialization = (
        updated_trainer.specialization
    )

    db.commit()

    return {
        "message": "Trainer updated successfully"
    }




# Endpoint to delete a trainer. Only accessible by admins.
@router.delete("/trainers/{trainer_id}")

def delete_trainer(

    trainer_id: int,
    current_user = Depends(
        allow_roles(["admin"])
    ),

    db: Session = Depends(get_db)
):

    trainer = db.query(Trainer).filter(

        Trainer.id == trainer_id

    ).first()


    if not trainer:

        raise HTTPException(

            status_code=404,

            detail="Trainer not found"
        )


    # remove trainer from members

    members = db.query(Member).filter(

        Member.trainer_id == trainer_id

    ).all()


    for member in members:

        member.trainer_id = None


    db.commit()


    # now delete trainer

    db.delete(trainer)

    db.commit()


    return {

        "message": "Trainer deleted successfully"
    }