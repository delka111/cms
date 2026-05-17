from pydantic import BaseModel, EmailStr, ConfigDict, Field
from typing import Optional 


# Данные, которые приходят к нам при регистрации (Request)
class UserCreate(BaseModel):
    email: EmailStr
    password: str
    
# Данные, которые мы отправляем обратно клиенту (Response)
class UserOut(BaseModel):
    id: int
    email: EmailStr
    is_active: bool
    
    # Современный синтаксис Pydantic V2 для работы с SQLAlchemy
    model_config = ConfigDict(from_attributes=True)
    
    