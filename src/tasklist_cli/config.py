from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="TASKLIST_", extra="ignore")

    db_path: str = str(Path.home() / ".tasklist" / "tasks.json")


def get_settings() -> Settings:
    return Settings()
