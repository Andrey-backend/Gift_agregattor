from fastapi import FastAPI, Query
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

app = FastAPI(title="Telegram Gift Aggregator", version="1.0.0")


class Gift(BaseModel):
    id: str
    name: str
    cost_stars: int
    rarity: str
    image_url: Optional[str] = None


# Мок-данные
MOCK_GIFTS = [
    Gift(id="birthday_cake", name="Birthday Cake", cost_stars=100, rarity="common"),
    Gift(id="rose_bouquet", name="Rose Bouquet", cost_stars=250, rarity="uncommon"),
    Gift(id="diamond_ring", name="Diamond Ring", cost_stars=500, rarity="rare"),
    Gift(id="golden_watch", name="Golden Watch", cost_stars=750, rarity="epic"),
    Gift(id="starship", name="Starship", cost_stars=1000, rarity="legendary"),
]


@app.get("/")
async def root():
    return {
        "message": "Telegram Gift Aggregator API",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": [
            "/api/v1/gifts",
            "/api/v1/gifts/{gift_id}",
            "/api/v1/search?query=rose",
            "/api/v1/popular?limit=5",
            "/api/v1/health"
        ]
    }


@app.get("/api/v1/gifts")
async def get_all_gifts():
    return {
        "success": True,
        "data": MOCK_GIFTS,
        "error": None
    }


@app.get("/api/v1/gifts/{gift_id}")
async def get_gift_detail(gift_id: str):
    for gift in MOCK_GIFTS:
        if gift.id == gift_id:
            return {
                "success": True,
                "data": {
                    **gift.model_dump(),
                    "description": f"Description of {gift.name}",
                    "models": [
                        {"name": "base", "price_stars": gift.cost_stars},
                        {"name": "gold", "price_stars": gift.cost_stars * 3}
                    ],
                    "marketplace_prices": [
                        {"source": "fragment.com", "price_usd": gift.cost_stars / 100},
                        {"source": "getgems.io", "price_usd": gift.cost_stars / 100 * 1.2}
                    ]
                },
                "error": None
            }
    return {
        "success": False,
        "data": None,
        "error": f"Gift '{gift_id}' not found"
    }


@app.get("/api/v1/search")
async def search_gifts(
    query: str = Query(..., min_length=1),
    rarity: Optional[str] = None
):
    results = []
    for gift in MOCK_GIFTS:
        if query.lower() in gift.name.lower():
            if rarity and gift.rarity != rarity.lower():
                continue
            results.append(gift)
    return {
        "success": True,
        "data": results,
        "error": None
    }


@app.get("/api/v1/popular")
async def get_popular_gifts(limit: int = Query(5, ge=1, le=20)):
    return {
        "success": True,
        "data": [
            {"gift_id": g.id, "name": g.name, "popularity_score": 100 - i * 10, "total_sales": 1000 - i * 100}
            for i, g in enumerate(MOCK_GIFTS[:limit])
        ],
        "error": None
    }


@app.get("/api/v1/health")
async def health_check():
    return {
        "status": "ok",
        "version": "1.0.0",
        "timestamp": datetime.now().isoformat()
    }


@app.get("/api/v1/collections")
async def get_collections():
    return {
        "success": True,
        "data": [
            {"id": "holiday_2025", "name": "Holiday Collection 2025", "total_gifts": 5, "rarity_distribution": {"common": 2, "uncommon": 1, "rare": 1, "legendary": 1}},
            {"id": "birthday_set", "name": "Birthday Set", "total_gifts": 3, "rarity_distribution": {"common": 1, "uncommon": 1, "rare": 1}}
        ],
        "error": None
    }


@app.get("/api/v1/gifts/{gift_id}/price-history")
async def get_price_history(gift_id: str):
    for gift in MOCK_GIFTS:
        if gift.id == gift_id:
            return {
                "success": True,
                "data": {
                    "gift_id": gift_id,
                    "current_price": gift.cost_stars / 100,
                    "history": [
                        {"date": "2026-07-01", "price": gift.cost_stars / 100 * 1.5},
                        {"date": "2026-07-15", "price": gift.cost_stars / 100 * 1.2},
                        {"date": "2026-08-01", "price": gift.cost_stars / 100}
                    ]
                },
                "error": None
            }
    return {
        "success": False,
        "data": None,
        "error": f"Gift '{gift_id}' not found"
    }