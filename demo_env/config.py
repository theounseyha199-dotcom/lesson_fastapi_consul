from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


# Pydantic converts environment values to the declared types and validates them.
class Settings(BaseSettings):
    app_name: str
    app_port: int
    debug: bool

    model_config = SettingsConfigDict(
        # Resolve .env beside this module regardless of the working directory.
        env_file=Path(__file__).with_name(".env")
    )


# Load settings once during import. Shell variables override values from .env.
settings = Settings()
