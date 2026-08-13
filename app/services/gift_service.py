from typing import List, Optional
from app.domain.interfaces.gift_provider import IGiftProvider
from app.domain.models import Gift, GiftDetail, PriceHistory, Collection
from app.infrastructure.cache.redis_cache import RedisCache
from app.core.exceptions import GiftNotFoundError
import asyncio


class GiftService:
    def __init__(self, providers: List[IGiftProvider], cache: RedisCache):
        self._providers = providers
        self._cache = cache
        self._cache_ttl = 300

    async def _get_from_cache_or_provider(self, cache_key: str, provider_method, *args, **kwargs):
        cached = await self._cache.get(cache_key)
        if cached:
            return cached

        for provider in self._providers:
            try:
                result = await provider_method(provider, *args, **kwargs)
                if result:
                    await self._cache.set(cache_key, result, self._cache_ttl)
                    return result
            except Exception:
                continue

        return None

    async def get_all_gifts(self) -> List[Gift]:
        cache_key = "gifts:all"
        cached = await self._cache.get(cache_key)
        if cached:
            return [Gift(**g) for g in cached]

        for provider in self._providers:
            try:
                result = await provider.get_all_gifts()
                if result:
                    await self._cache.set(cache_key, [g.model_dump() for g in result], self._cache_ttl)
                    return result
            except Exception:
                continue

        return []

    async def get_gift_detail(self, gift_id: str) -> Optional[GiftDetail]:
        cache_key = f"gift:{gift_id}:detail"
        cached = await self._cache.get(cache_key)
        if cached:
            return GiftDetail(**cached)

        for provider in self._providers:
            try:
                result = await provider.get_gift_detail(gift_id)
                if result:
                    await self._cache.set(cache_key, result.model_dump(), self._cache_ttl)
                    return result
            except Exception:
                continue

        raise GiftNotFoundError(gift_id)

    async def search_gifts(self, query: str, rarity: Optional[str] = None) -> List[Gift]:
        cache_key = f"gifts:search:{query}:{rarity or 'all'}"
        cached = await self._cache.get(cache_key)
        if cached:
            return [Gift(**g) for g in cached]

        all_results = []
        for provider in self._providers:
            try:
                result = await provider.search_gifts(query, rarity)
                all_results.extend(result)
            except Exception:
                continue

        if all_results:
            await self._cache.set(cache_key, [g.model_dump() for g in all_results], self._cache_ttl)

        return all_results

    async def get_price_history(self, gift_id: str) -> Optional[PriceHistory]:
        cache_key = f"gift:{gift_id}:price-history"
        cached = await self._cache.get(cache_key)
        if cached:
            return PriceHistory(**cached)

        for provider in self._providers:
            try:
                result = await provider.get_price_history(gift_id)
                if result:
                    await self._cache.set(cache_key, result.model_dump(), self._cache_ttl)
                    return result
            except Exception:
                continue

        return None

    async def get_collections(self) -> List[Collection]:
        cache_key = "gifts:collections"
        cached = await self._cache.get(cache_key)
        if cached:
            return [Collection(**c) for c in cached]

        all_results = []
        for provider in self._providers:
            try:
                result = await provider.get_collections()
                all_results.extend(result)
            except Exception:
                continue

        if all_results:
            await self._cache.set(cache_key, [c.model_dump() for c in all_results], self._cache_ttl)

        return all_results

    async def get_popular_gifts(self, limit: int = 10) -> List[dict]:
        cache_key = f"gifts:popular:{limit}"
        cached = await self._cache.get(cache_key)
        if cached:
            return cached

        for provider in self._providers:
            try:
                result = await provider.get_popular_gifts(limit)
                if result:
                    await self._cache.set(cache_key, result, self._cache_ttl)
                    return result
            except Exception:
                continue

        return []