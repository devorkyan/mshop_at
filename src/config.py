"""Настройки автотестов."""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    base_url: str = "http://localhost:8000"
    database_url: str = "postgresql://mshop:mshop@localhost:5432/mshop"
    request_timeout: float = 10.0

    # Администратор из sql/schema_insert.sql проекта mshop
    admin_id: int = 1
    admin_email: str = "admin@mshop.com"
    admin_password: str = "admin12345"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
