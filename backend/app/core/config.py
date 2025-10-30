from pathlib import Path
from pydantic.v1 import BaseSettings


class Settings(BaseSettings):
    # Основные настройки
    PROJECT_NAME: str = "Storage Book"
    PROJECT_VERSION: str = "1.0.0"

    # Пути
    BASE_DIR = Path(__file__).parent.parent.parent

    USERS_JSON_PATH: Path = BASE_DIR / "data" / "users.json"
    SESSIONS_JSON_PATH: Path = BASE_DIR / "data" / "sessions.json"

    PHOTO_DIR = BASE_DIR / "data" / "photos"

    USER_BOOK_DIR = BASE_DIR / "data" / "users"

settings = Settings()