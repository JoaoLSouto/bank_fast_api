from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", extra="ignore", env_file_encoding="utf-8"
    )

    database_url: str = "sqlite:///./bank.db"
    environment: str = "development"
    secret_key: str = "your-secret-key-change-this"
    access_token_expire_minutes: int = 60


settings = Settings()
