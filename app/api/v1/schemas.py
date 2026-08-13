from pydantic import BaseModel
from typing import Optional, List
from app.domain.models import Gift, GiftDetail, PriceHistory, Collection


class GiftListResponse(BaseModel):
    success: bool = True
    data: List[Gift] = []
    error: Optional[str] = None


class GiftDetailResponse(BaseModel):
    success: bool = True
    data: Optional[GiftDetail] = None
    error: Optional[str] = None


class PriceHistoryResponse(BaseModel):
    success: bool = True
    data: Optional[PriceHistory] = None
    error: Optional[str] = None


class CollectionsResponse(BaseModel):
    success: bool = True
    data: List[Collection] = []
    error: Optional[str] = None


class PopularGiftsResponse(BaseModel):
    success: bool = True
    data: List[dict] = []
    error: Optional[str] = None


class SearchResponse(BaseModel):
    success: bool = True
    data: List[Gift] = []
    error: Optional[str] = None