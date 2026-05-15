from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    DATABASE_URL: str = Field(default="postgresql+asyncpg://postgres:postgres@localhost:5432/org_structure")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()