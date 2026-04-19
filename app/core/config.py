from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class Settings(BaseSettings):
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_HOST: str
    POSTGRES_PORT: int
    POSTGRES_DB: str
    
    # Настройки безопасности (JWT)
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCES_TOKEN_EXPIRE_MINUTES: int = 30
    
    # Вычисляемое свойство для SQLAlchemy
    @property
    def database_url(self) -> str:
        return f"postgresql://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"
    
    # Указываем, откуда брать переменные
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
        
# Создаем объект, который будем импортировать в другие файлы
settings = Settings()