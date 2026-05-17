# from passlib.context import CryptContext

# # Настраиваем bcrypt для хеширования
# pwd_context = CryptContext(schemes=["bcrypt"], deprecated=True)

# def hesh_password(password: str) -> str:
#     return pwd_context.hash(password)

# def verify_password(plain_password: str, hashed_password: str) -> bool:
#     return pwd_context.verify(plain_password, hashed_password)

import bcrypt

def hash_password(password: str) -> str:
    # 1. Переводим строку пароля в байты (utf-8)
    password_bytes = password.encode("utf-8")
    
    # 2. Генерируем соль (по умолчанию 12 раундов сложности)
    salt = bcrypt.gensalt()
    
    # 3. Хэшируем и декодируем обратно в строку для сохранения в БД
    hashed_bytes = bcrypt.hashpw(password_bytes, salt)
    return hashed_bytes.decode("utf-8")

def verify_password(plain_password:str, hashed_password:str) -> bool:
    # Переводим обе строки в байты и сравниваем
    return bcrypt.checkpw(
        plain_password.encode("utf-8"),
        hashed_password.encode("utf-8")
    )
    
    
