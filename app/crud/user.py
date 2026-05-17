from sqlalchemy.orm import Session
from sqlalchemy import select

from app.models.user import User
from app.schemas.user import UserCreate
from app.core.security import hash_password


def get_user_by_email(db: Session, email: str):
    statment = select(User).where(User.email == email)
    return db.execute(statment).scalar_one_or_none()

def create_user(db: Session, user_in: UserCreate):
    new_user = User(
        email = user_in.email,
        hashed_password = hash_password(user_in.password)
    )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return new_user