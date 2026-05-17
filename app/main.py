from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.api.auth import router as auth_router


# Здесь можно настроить логику старта и остановки приложения
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Действия при запуске (например, подключение к БД)
    yield
    # Действия при остановке (например, разрыв соединений)

app = FastAPI(
    title="CMS Project",
    version="1.0.0",
    lifespan=lifespan
    )

app.include_router(
    auth_router,
    prefix="/api/v1",
    tags=["Authentication"]
)


app.get("/", tags=["Root"])
def root():
    return {"message": "Welcome to CMS API"}