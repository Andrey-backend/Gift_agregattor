from abc import ABC, abstractmethod
from typing import List, Optional
from app.domain.models import Gift, GiftDetail, MarketplacePrice, PriceHistory, Collection


class IGiftProvider(ABC):
    @abstractmethod
    async def get_all_gifts(self) -> List[Gift]:
        pass

    @abstractmethod
    async def get_gift_detail(self, gift_id: str) -> Optional[GiftDetail]:
        pass

    @abstractmethod
    async def search_gifts(self, query: str, rarity: Optional[str] = None) -> List[Gift]:
        pass

    @abstractmethod
    async def get_price_history(self, gift_id: str) -> Optional[PriceHistory]:
        pass

    @abstractmethod
    async def get_collections(self) -> List[Collection]:
        pass

    @abstractmethod
    async def get_popular_gifts(self, limit: int) -> List[dict]:
        pass