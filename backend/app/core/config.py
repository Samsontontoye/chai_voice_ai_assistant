from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "CHAI Voice"
    app_env: str = "development"
    debug: bool = True

    openai_api_key: str | None = None
    openai_model: str = ""

    backend_host: str = "127.0.0.1"
    backend_port: int = 8000

    frontend_origin: str = "http://localhost:5173"

    database_url: str = "sqlite:///./chai_voice.db"
    log_level: str = "INFO"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()