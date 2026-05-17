from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session 

from app.crud import user as user_crud
from app.core.database import get_db
from app.schemas.user import UserCreate, UserOut



# Создаем объект роутера
# prefix — добавит /auth ко всем эндпоинтам этого файла
# tags — сгруппирует их в документации Swagger
router = APIRouter(prefix='/auth', tags=["Authentication"])


@router.post("/register", response_model=UserOut)
def register_user(user_in: UserCreate, db: Session = Depends(get_db)):
    # 1. Используем сервис для проверки
    db_user = user_crud.get_user_by_email(db, email=user_in.email)
    if db_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User with this email already exists"
        )
        
    # 2. Используем сервис для создания
    return user_crud.create_user(db, user_in=user_in)



# @router.post("/register", response_model=UserOut, status_code=status.HTTP_201_CREATED)
# def register_user(user_in: UserCreate, db:Session = Depends(get_db)):
    # # Тот самый современный синтаксис SQLAlchemy 2.0
    # statment = select(User).where(User.email == user_in.email) 
    # db_user = db.execute(statment).scalar_one_or_none()
    
    # # ДОБАВЬ ЭТУ СТРОКУ ДЛЯ ТЕСТА:
    # print(f"DEBUG: Checking email {user_in.email}. Found in DB: {db_user}")
    
    # if db_user:
    #     raise HTTPException(
    #         status_code=status.HTTP_400_BAD_REQUEST,
    #         detail="User with this email already exists"
    #     )
    
    # # Создаем объект (имя аргумента должно строго совпадать с полем в классе User)
    # new_user = User(
    #     email = user_in.email,
    #     hashed_password = hash_password(user_in.password)
    # )
    
    
    # db.add(new_user)
    # db.commit()
    # db.refresh(new_user)
    
    
    # return new_user