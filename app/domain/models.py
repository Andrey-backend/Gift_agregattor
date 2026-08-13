from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from decimal import Decimal
from enum import Enum


class Rarity(str, Enum):
    COMMON = "common"
    UNCOMMON = "uncommon"
    RARE = "rare"
    EPIC = "epic"
    LEGENDARY = "legendary"


class GiftModel(BaseModel):
    name: str
    price_stars: int
    image_url: Optional[str] = None


class Gift(BaseModel):
    id: str
    name: str
    description: Optional[str] = None
    cost_stars: int
    rarity: Rarity
    image_url: Optional[str] = None
    models: List[GiftModel] = []
    collection_id: Optional[str] = None


class MarketplacePrice(BaseModel):
    source: str
    price_usd: Decimal
    available: bool = True
    last_updated: datetime


class GiftDetail(Gift):
    marketplace_prices: List[MarketplacePrice] = []
    total_supply: Optional[int] = None
    unique_owners: Optional[int] = None


class PriceHistoryPoint(BaseModel):
    date: str
    price: Decimal


class PriceHistory(BaseModel):
    gift_id: str
    current_price: Decimal
    history: List[PriceHistoryPoint] = []


class GiftSearchResult(BaseModel):
    id: str
    name: str
    cost_stars: int
    rarity: Rarity
    image_url: Optional[str] = None


class Collection(BaseModel):
    id: str
    name: str
    description: Optional[str] = None
    total_gifts: int
    rarity_distribution: dict[str, int]


class PopularGift(BaseModel):
    gift_id: str
    name: str
    popularity_score: int
    total_sales: int


class SuccessResponse(BaseModel):
    success: bool = True
    data: Optional[dict] = None
    error: Optional[str] = None