from functools import lru_cache

from pydantic import (
    AliasChoices,
    Field,
)
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=(".env", ".env.local"),
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    app_name: str = Field(
        default="the-machine-api", validation_alias=AliasChoices("APP_NAME")
    )
    app_version: str = Field(
        default="0.0.1", validation_alias=AliasChoices("APP_VERSION")
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings: Settings = get_settings()
