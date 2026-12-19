from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    gemini_api_key: str = ""
    database_url: str = "sqlite:///./data/itassist.db"
    chroma_persist_directory: str = "./data/chroma"
    app_env: str = "development"
    jwt_secret: str = "change-this-development-secret"
    max_upload_mb: int = 10

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


@lru_cache
def get_settings() -> Settings:
    return Settings()


def ensure_data_dirs() -> None:
    Path("data").mkdir(parents=True, exist_ok=True)
