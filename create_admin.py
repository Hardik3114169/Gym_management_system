import os
from data.connection import SessionLocal
from data.base import Base
from models.user import User
from models.member import Member
from models.trainer import Trainer
from models.attendance import Attendance
from models.workout import WorkoutPlan
from models.diet import DietPlan
from models.membership import MembershipPlan
from models.notification import Notification
from models.payment import Payment
from data.connection import engine

# Workaround for passlib + bcrypt 4.x issue
import bcrypt
if not hasattr(bcrypt, "__about__"):
    class About:
        __version__ = bcrypt.__version__
    bcrypt.__about__ = About()

from utils.security import hash_password

def create_admin():
    print("DEBUG: Running create_admin.py - v2")
    # Create tables if they don't exist
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    try:
        # Check if admin already exists
        admin = db.query(User).filter(User.role == "admin").first()
        if admin:
            print("Admin already exists! Updating password...")
            import bcrypt
            salt = bcrypt.gensalt()
            admin.password = bcrypt.hashpw("admin123".encode('utf-8'), salt).decode('utf-8')
            db.commit()
            print("Admin password updated successfully!")
            
            # Test password verification
            from utils.security import verify_password
            try:
                result = verify_password("admin123", admin.password)
                print(f"Password verification test for admin: {result}")
            except Exception as e:
                print(f"Password verification test failed with exception: {e}")
            return
            
        import bcrypt
        salt = bcrypt.gensalt()
        hashed_password = bcrypt.hashpw("admin123".encode('utf-8'), salt).decode('utf-8')
        new_user = User(
            email="admin@example.com",
            password=hashed_password,
            role="admin"
        )
        db.add(new_user)
        db.commit()
        print("Admin created successfully!")
        
        # List all users
        users = db.query(User).all()
        print("Existing Users:")
        for u in users:
            print(f" - {u.email} (Role: {u.role})")
            
        # Test password verification
        from utils.security import verify_password
        admin_user = db.query(User).filter(User.email == "admin@example.com").first()
        if admin_user:
            try:
                result = verify_password("admin123", admin_user.password)
                print(f"Password verification test: {result}")
            except Exception as e:
                print(f"Password verification test failed with exception: {e}")
        print("Email: admin@example.com")
        print("Password: admin123")
    except Exception as e:
        print(f"Error: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    create_admin()
