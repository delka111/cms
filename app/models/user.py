from __future__ import annotations

from typing import List, TYPE_CHECKING
from sqlalchemy import String, Boolean, text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.database import Base

if TYPE_CHECKING:
    from app.models.post import Post

class User(Base):
    __tablename__ = "users"
    
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    
    # Рекомендуется явно указывать длину String для email
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    
    # Исправлена опечатка в password
    hashed_password: Mapped[str] = mapped_column(String(1024))
    
    # server_default гарантирует наличие значения на уровне БД
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, server_default=text("true"))
    
    # Исправлена опечатка в delete-orphan
    posts: Mapped[List["Post"]] = relationship(
        back_populates="author", 
        cascade="all, delete-orphan"
    )