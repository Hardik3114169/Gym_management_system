# pyrefly: ignore [missing-import]
from data.connection import engine

# pyrefly: ignore [missing-import]
from data.base import Base

from models.member import Member 
from models.attendance import Attendance
from models.payment import Payment
from models.diet import DietPlan
from models.membership import MembershipPlan
from models.trainer import Trainer
from models.workout import WorkoutPlan
from models.user import User
from models.notification import Notification


Base.metadata.create_all(bind=engine)

print("Tables created successfully")