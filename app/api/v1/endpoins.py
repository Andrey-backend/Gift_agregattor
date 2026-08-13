from fastapi import APIRouter, Depends, Query
from typing import Optional
from app.services.gift_service import GiftService
from app.api.dependencies import get_gift_service
from app.api.v1.schemas import (
    GiftListResponse,
    GiftDetailResponse,
    PriceHistoryResponse,
    CollectionsResponse,
    PopularGiftsResponse,
    SearchResponse
)
from app.core.exceptions import GiftNotFoundError

router = APIRouter()


@router.get("/gifts", response_model=GiftListResponse)
async def get_all_gifts(
    service: GiftService = Depends(get_gift_service)
):
    try:
        data = await service.get_all_gifts()
        return GiftListResponse(data=data)
    except Exception as e:
        return GiftListResponse(success=False, error=str(e), data=[])


@router.get("/gifts/{gift_id}", response_model=GiftDetailResponse)
async def get_gift_detail(
    gift_id: str,
    service: GiftService = Depends(get_gift_service)
):
    try:
        data = await service.get_gift_detail(gift_id)
        return GiftDetailResponse(data=data)
    except GiftNotFoundError as e:
        return GiftDetailResponse(success=False, error=e.detail)
    except Exception as e:
        return GiftDetailResponse(success=False, error=str(e))


@router.get("/search", response_model=SearchResponse)
async def search_gifts(
    query: str = Query(..., min_length=1),
    rarity: Optional[str] = None,
    service: GiftService = Depends(get_gift_service)
):
    try:
        data = await service.search_gifts(query, rarity)
        return SearchResponse(data=data)
    except Exception as e:
        return SearchResponse(success=False, error=str(e), data=[])


@router.get("/gifts/{gift_id}/price-history", response_model=PriceHistoryResponse)
async def get_price_history(
    gift_id: str,
    service: GiftService = Depends(get_gift_service)
):
    try:
        data = await service.get_price_history(gift_id)
        if not data:
            return PriceHistoryResponse(success=False, error="No history found")
        return PriceHistoryResponse(data=data)
    except Exception as e:
        return PriceHistoryResponse(success=False, error=str(e))


@router.get("/collections", response_model=CollectionsResponse)
async def get_collections(
    service: GiftService = Depends(get_gift_service)
):
    try:
        data = await service.get_collections()
        return CollectionsResponse(data=data)
    except Exception as e:
        return CollectionsResponse(success=False, error=str(e), data=[])


@router.get("/popular", response_model=PopularGiftsResponse)
async def get_popular_gifts(
    limit: int = Query(10, ge=1, le=50),
    service: GiftService = Depends(get_gift_service)
):
    try:
        data = await service.get_popular_gifts(limit)
        return PopularGiftsResponse(data=data)
    except Exception as e:
        return PopularGiftsResponse(success=False, error=str(e), data=[])


@router.get("/health")
async def health_check():
    return {"status": "ok", "version": "1.0.0"}