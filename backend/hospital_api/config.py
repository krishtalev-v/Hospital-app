from functools import lru_cache

from pydantic import DirectoryPath, PostgresDsn
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings, read from environment variables or the .env file."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    database_url: PostgresDsn
    sql_echo: bool = False
    # Static site served at "/"; relative paths are resolved from the working directory.
    frontend_dir: DirectoryPath | None = None


@lru_cache
def get_settings() -> Settings:
    return Settings()
