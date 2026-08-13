import json
from typing import Optional, Any
from redis.asyncio import Redis
from app.domain.interfaces.gift_provider import IGiftProvider
from app.core.exceptions import CacheError
from app.core.config import get_settings


class RedisCache:
    def __init__(self):
        self.settings = get_settings()
        self._client: Optional[Redis] = None

    async def _get_client(self) -> Redis:
        if self._client is None:
            self._client = Redis.from_url(
                self.settings.REDIS_URL,
                decode_responses=True
            )
        return self._client

    async def get(self, key: str) -> Optional[Any]:
        try:
            client = await self._get_client()
            data = await client.get(key)
            return json.loads(data) if data else None
        except Exception as e:
            raise CacheError(f"Redis get error: {str(e)}")

    async def set(self, key: str, value: Any, ttl: int = 300) -> None:
        try:
            client = await self._get_client()
            await client.setex(
                key,
                ttl,
                json.dumps(value, default=str)
            )
        except Exception as e:
            raise CacheError(f"Redis set error: {str(e)}")

    async def delete(self, key: str) -> None:
        try:
            client = await self._get_client()
            await client.delete(key)
        except Exception as e:
            raise CacheError(f"Redis delete error: {str(e)}")

    async def exists(self, key: str) -> bool:
        try:
            client = await self._get_client()
            return await client.exists(key) > 0
        except Exception as e:
            raise CacheError(f"Redis exists error: {str(e)}")