
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).parent
SCHEMA_PATH = BASE_DIR / "schema.sql"
DB_PATH = BASE_DIR / "room_book.db"


# Подключение к базе данных
def get_connection():
    conn = sqlite3.connect(DB_PATH)

    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")

    return conn


# Инициализация базы данных
def init_db():

    # Проверяем, существует ли база данных
    if DB_PATH.exists():
        print("\nБаза данных уже существует.")
        return

    # Читаем SQL-код схемы
    with open(SCHEMA_PATH, encoding="utf-8") as f:
        script = f.read()

    conn = get_connection()

    try:
        conn.executescript(script)
        conn.commit()

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()

    print("\nБаза данных создана.")


# Запуск инициализации при запуске этого файла
if __name__ == "__main__":
    init_db()

