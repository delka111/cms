from __future__ import annotations # 1. Позволяет использовать типы до их определения

from typing import TYPE_CHECKING
from datetime import datetime

from sqlalchemy import Text, String, ForeignKey, func # func для работы с серверным временем
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base

if TYPE_CHECKING:
    # Импортируем только для статической проверки (IDE, Mypy)
    from app.models.user import User

class Post(Base):
    __tablename__ = "posts"
    
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(250)) # nullable=False не нужен, Mapped[str] сам это делает
    content: Mapped[str] = mapped_column(Text)
    
    # Рекомендуется использовать func.now(), чтобы время ставила БД, а не Python
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    
    author_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    
    # Благодаря 'from __future__ import annotations' кавычки вокруг User не обязательны, 
    # но в SQLAlchemy 2.0 их часто оставляют для надежности.
    author: Mapped["User"] = relationship(back_populates="posts")