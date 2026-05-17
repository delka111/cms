from sqlalchemy import text
from app.core.database import SessionLocal

def check_users():
    db = SessionLocal()
    try:
        # Получаем всех пользователей из таблицы
        result = db.execute(text("SELECT id, email FROM users")).all()
        print(f"✅ Подключение успешно!")
        print(f"👥 Список пользователей в базе ({len(result)}):")
        for user in result:
            print(f" - ID: {user.id}, Email: {user.email}")
    except Exception as e:
        print(f"❌ Ошибка: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    check_users()