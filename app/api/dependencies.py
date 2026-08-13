from functools import lru_cache
from app.infrastructure.providers.telegram_gifts_provider import TelegramGiftsProvider
from app.infrastructure.providers.gift_asset_provider import GiftAssetProvider
from app.infrastructure.cache.redis_cache import RedisCache
from app.services.gift_service import GiftService


@lru_cache()
def get_cache() -> RedisCache:
    return RedisCache()


@lru_cache()
def get_telegram_provider() -> TelegramGiftsProvider:
    return TelegramGiftsProvider()


@lru_cache()
def get_gift_asset_provider() -> GiftAssetProvider:
    return GiftAssetProvider()


@lru_cache()
def get_gift_service(
    cache: RedisCache = get_cache()
) -> GiftService:
    providers = [
        get_telegram_provider(),
        get_gift_asset_provider()
    ]
    return GiftService(providers, cache)