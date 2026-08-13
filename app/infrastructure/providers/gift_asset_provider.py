import httpx
from typing import List, Optional
from decimal import Decimal
from datetime import datetime
from app.domain.interfaces.gift_provider import IGiftProvider
from app.domain.models import Gift, GiftDetail, MarketplacePrice, PriceHistory, Collection, Rarity, GiftModel
from app.core.config import get_settings
from app.core.exceptions import ProviderError


class GiftAssetProvider(IGiftProvider):
    def __init__(self):
        self.settings = get_settings()
        self.base_url = self.settings.GIFT_ASSET_API_URL

    async def _request(self, endpoint: str) -> dict:
        async with httpx.AsyncClient(timeout=self.settings.REQUEST_TIMEOUT) as client:
            try:
                response = await client.get(f"{self.base_url}{endpoint}")
                response.raise_for_status()
                return response.json()
            except httpx.HTTPStatusError as e:
                raise ProviderError(f"GiftAsset API error: {e.response.status_code}")
            except Exception as e:
                raise ProviderError(f"GiftAsset API error: {str(e)}")

    async def get_all_gifts(self) -> List[Gift]:
        data = await self._request("/api/v1/gifts/list")
        return [self._parse_gift(g) for g in data.get("gifts", [])]

    async def get_gift_detail(self, gift_id: str) -> Optional[GiftDetail]:
        data = await self._request(f"/api/v1/gifts/{gift_id}")
        if not data:
            return None
        return self._parse_gift_detail(data)

    async def search_gifts(self, query: str, rarity: Optional[str] = None) -> List[Gift]:
        params = {"query": query}
        if rarity:
            params["rarity"] = rarity
        data = await self._request(f"/api/v1/gifts/search?query={query}&rarity={rarity}" if rarity else f"/api/v1/gifts/search?query={query}")
        return [self._parse_gift(g) for g in data.get("gifts", [])]

    async def get_price_history(self, gift_id: str) -> Optional[PriceHistory]:
        data = await self._request(f"/api/v1/gifts/{gift_id}/price-history")
        return PriceHistory(
            gift_id=gift_id,
            current_price=Decimal(str(data.get("current_price", 0))),
            history=[
                PriceHistoryPoint(
                    date=point["date"],
                    price=Decimal(str(point["price"]))
                )
                for point in data.get("history", [])
            ]
        )

    async def get_collections(self) -> List[Collection]:
        data = await self._request("/api/v1/gifts/collections")
        return [
            Collection(
                id=col["id"],
                name=col["name"],
                description=col.get("description"),
                total_gifts=col["total_gifts"],
                rarity_distribution=col.get("rarity_distribution", {})
            )
            for col in data.get("collections", [])
        ]

    async def get_popular_gifts(self, limit: int) -> List[dict]:
        data = await self._request(f"/api/v1/gifts/popular?limit={limit}")
        return data.get("popular", [])

    def _parse_gift(self, data) -> Gift:
        return Gift(
            id=data["id"],
            name=data["name"],
            description=data.get("description", ""),
            cost_stars=data.get("cost_stars", 0),
            rarity=Rarity(data.get("rarity", "common")),
            image_url=data.get("image_url"),
            models=[GiftModel(**m) for m in data.get("models", [])],
            collection_id=data.get("collection_id")
        )

    def _parse_gift_detail(self, data) -> GiftDetail:
        gift = self._parse_gift(data)
        return GiftDetail(
            **gift.model_dump(),
            marketplace_prices=[
                MarketplacePrice(
                    source=p["source"],
                    price_usd=Decimal(str(p["price_usd"])),
                    available=p.get("available", True),
                    last_updated=datetime.fromisoformat(p.get("last_updated", "2026-01-01T00:00:00"))
                )
                for p in data.get("marketplace_prices", [])
            ],
            total_supply=data.get("total_supply"),
            unique_owners=data.get("unique_owners")
        )