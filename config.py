"""Teengro backend config - env for Gemini, CORS, and Render."""
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    gemini_api_key: str = ""
    frontend_url: str = ""  # Vercel URL for CORS, e.g. https://teengro.vercel.app

    class Config:
        env_file = ".env"
        extra = "ignore"


def get_settings() -> Settings:
    return Settings()
