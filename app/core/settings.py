from pydantic_settings import SettingsConfigDict, BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "Agentic HR Backend"
    APP_VERSION: str = "0.1.0"
    DEBUG: bool = True

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()