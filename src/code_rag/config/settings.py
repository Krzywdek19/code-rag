from functools import lru_cache
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


AppEnvironment = Literal["local", "test", "production"]


class Settings(BaseSettings):
    app_name: str = "Code RAG API"
    app_version: str = "0.1.0"
    app_env: AppEnvironment = "local"
    app_debug: bool = False

    database_url: str = (
        "postgresql+psycopg://postgres:postgres@localhost:5432/code_rag"
    )
    database_echo: bool = False

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()