from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    APP_NAME: str = "Telegram Gift Aggregator"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False

    REDIS_URL: str = "redis://localhost:6379"
    REDIS_CACHE_TTL: int = 300

    GIFT_ASSET_API_URL: str = "https://api.giftasset.pro"

    REQUEST_TIMEOUT: int = 10
    MAX_RETRIES: int = 3

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache()
def get_settings() -> Settings:
    return Settings()