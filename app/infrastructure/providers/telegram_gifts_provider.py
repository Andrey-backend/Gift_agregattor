import asyncio
from typing import List, Optional
from decimal import Decimal
from app.domain.interfaces.gift_provider import IGiftProvider
from app.domain.models import Gift, GiftDetail, MarketplacePrice, PriceHistory, Collection, Rarity, GiftModel


class TelegramGiftsProvider(IGiftProvider):
    def __init__(self):
        self._client = None

    def _get_client(self):
        if self._client is None:
            from TelegramGifts import TelegramGifts
            self._client = TelegramGifts()
        return self._client

    async def get_all_gifts(self) -> List[Gift]:
        client = self._get_client()
        data = await asyncio.to_thread(client.get_regular_gifts)
        return [self._parse_gift(g) for g in data]

    async def get_gift_detail(self, gift_id: str) -> Optional[GiftDetail]:
        client = self._get_client()
        try:
            data = await asyncio.to_thread(client.get_gift, gift_id)
            if not data:
                return None
            return self._parse_gift_detail(data)
        except Exception:
            return None

    async def search_gifts(self, query: str, rarity: Optional[str] = None) -> List[Gift]:
        all_gifts = await self.get_all_gifts()
        result = []

        for gift in all_gifts:
            if query.lower() in gift.name.lower() or (gift.description and query.lower() in gift.description.lower()):
                if rarity and gift.rarity.value != rarity.lower():
                    continue
                result.append(gift)

        return result

    async def get_price_history(self, gift_id: str) -> Optional[PriceHistory]:
        # У библиотеки нет истории цен, возвращаем пустой объект
        detail = await self.get_gift_detail(gift_id)
        if not detail:
            return None

        return PriceHistory(
            gift_id=gift_id,
            current_price=Decimal(str(detail.cost_stars)) / Decimal("100"),
            history=[]
        )

    async def get_collections(self) -> List[Collection]:
        # У библиотеки нет коллекций, генерируем из данных
        all_gifts = await self.get_all_gifts()
        collections_map = {}

        for gift in all_gifts:
            if gift.collection_id:
                if gift.collection_id not in collections_map:
                    collections_map[gift.collection_id] = {
                        "id": gift.collection_id,
                        "name": gift.collection_id.replace("_", " ").title(),
                        "total_gifts": 0,
                        "rarity_distribution": {}
                    }
                collections_map[gift.collection_id]["total_gifts"] += 1
                rarity_key = gift.rarity.value
                collections_map[gift.collection_id]["rarity_distribution"][rarity_key] = \
                    collections_map[gift.collection_id]["rarity_distribution"].get(rarity_key, 0) + 1

        return [Collection(**v) for v in collections_map.values()]

    async def get_popular_gifts(self, limit: int) -> List[dict]:
        # У библиотеки нет популярности, возвращаем первые limit
        all_gifts = await self.get_all_gifts()
        return [
            {
                "gift_id": gift.id,
                "name": gift.name,
                "popularity_score": 50,
                "total_sales": 0
            }
            for gift in all_gifts[:limit]
        ]

    def _parse_gift(self, data) -> Gift:
        return Gift(
            id=data.get("id", ""),
            name=data.get("name", ""),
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
                    source="telegram",
                    price_usd=Decimal(str(gift.cost_stars)) / Decimal("100"),
                    available=True,
                    last_updated=data.get("last_updated", "2026-01-01T00:00:00")
                )
            ],
            total_supply=data.get("total_supply"),
            unique_owners=data.get("unique_owners")
        )