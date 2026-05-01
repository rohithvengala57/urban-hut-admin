from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "UrbanHut Admin Backend"
    app_version: str = "0.1.0"
    database_url: str = "sqlite+pysqlite:///:memory:"
    admin_api_token: str = "dev-admin-token"
    admin_cors_origins: str = "http://localhost:5173"
    rate_limit_per_minute: int = 120


@lru_cache
def get_settings() -> Settings:
    return Settings()
