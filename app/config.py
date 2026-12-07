from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):

    App_Name: str = "Enterprise Incident Intelligence Platform"
    ENVIRONEMENT: str = "local"
    API_V1_PREFIX: str = "/api/v1"
    DB_URL:str
    DB_Username: str
    DB_Password: str
    ClaudeAPI: str

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )