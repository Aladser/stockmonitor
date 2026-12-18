from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Корневая папка проекта
BASE_DIR = Path(__file__).resolve().parents[2]

# Путь к локальной базе данных
DATABASE_DIR = BASE_DIR / "data"
DATABASE_DIR.mkdir(exist_ok=True)
DATABASE_URL = f"sqlite:///{DATABASE_DIR / 'market.db'}"

# Подключение к SQLite
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

# Фабрика сессий
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

# Базовый класс моделей
Base = declarative_base()
