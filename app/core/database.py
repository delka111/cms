from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.core.config import settings 

# 1. Создаем Engine (движок)
# Он отвечает за реальное соединение с PostgreSQL.
# Мы берем database_url из нашего класса Settings, который читает .env

engine = create_engine(settings.database_url)

# 2. Создаем фабрику сессий (SessionLocal)
# Каждый раз, когда нам нужно будет сделать запрос к БД, мы будем создавать 
# новую сессию через этот класс.
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)

# 3. Создаем базовый класс для моделей
# От него будут наследоваться наши User и Post, чтобы SQLAlchemy их видела.
Base = declarative_base()

# 4. Зависимость (Dependency) для FastAPI
# Это профессиональный способ передачи сессии в функции (эндпоинты).
def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()