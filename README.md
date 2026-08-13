# 🎁 Telegram Gift Aggregator API

**Telegram Gift Aggregator API** — это RESTful сервис на **FastAPI** для получения информации о подарках Telegram (Gifts). 

Проект предоставляет удобный интерфейс для поиска, фильтрации и получения детальной информации о подарках, включая их стоимость, редкость, историю цен и коллекции.

---

## 📦 Стек технологий

| Категория | Технологии |
|-----------|------------|
| **Язык** | Python 3.12+ |
| **Фреймворк** | FastAPI |
| **Валидация** | Pydantic v2 |
| **Сервер** | Uvicorn |
| **Кеширование** | Redis (опционально) |
| **Контейнеризация** | Docker, Docker Compose |

---

## ⚡ Быстрый старт

### 1️⃣ Клонирование репозитория
```bash
git clone https://github.com/Andrey-backend/Gift_agregattor.git
cd Gift_agregattor
2️⃣ Создание виртуального окружения
bash
python3 -m venv .venv
source .venv/bin/activate   # Linux/Mac
# или
.venv\Scripts\activate      # Windows
3️⃣ Установка зависимостей
pip install -r requirements.txt
4️⃣ Запуск сервера
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
Сервер будет доступен по адресу: http://localhost:8000

📚 Документация API
После запуска доступна интерактивная документация:

Swagger UI: http://localhost:8000/docs

ReDoc: http://localhost:8000/redoc

📋 Эндпоинты
1. Получить все подарки
http
GET /api/v1/gifts
Пример:
curl http://localhost:8000/api/v1/gifts
Ответ:

json
{
  "success": true,
  "data": [
    {
      "id": "birthday_cake",
      "name": "Birthday Cake",
      "cost_stars": 100,
      "rarity": "common",
      "image_url": null
    },
    {
      "id": "rose_bouquet",
      "name": "Rose Bouquet",
      "cost_stars": 250,
      "rarity": "uncommon",
      "image_url": null
    }
  ],
  "error": null
}
2. Получить детальную информацию о подарке
http
GET /api/v1/gifts/{gift_id}
Пример:

bash
curl http://localhost:8000/api/v1/gifts/birthday_cake
Ответ:

json
{
  "success": true,
  "data": {
    "id": "birthday_cake",
    "name": "Birthday Cake",
    "cost_stars": 100,
    "rarity": "common",
    "description": "Description of Birthday Cake",
    "models": [
      {"name": "base", "price_stars": 100},
      {"name": "gold", "price_stars": 300}
    ],
    "marketplace_prices": [
      {"source": "fragment.com", "price_usd": 1.0},
      {"source": "getgems.io", "price_usd": 1.2}
    ]
  },
  "error": null
}
3. Поиск подарков
http
GET /api/v1/search?query={text}&rarity={rarity}
Параметры:

Параметр	Описание	Пример
query	Поисковый запрос	rose
rarity	Фильтр по редкости	rare, uncommon
Пример:

bash
curl "http://localhost:8000/api/v1/search?query=rose&rarity=uncommon"
4. Получить топ популярных подарков
http
GET /api/v1/popular?limit={limit}
Пример:

bash
curl "http://localhost:8000/api/v1/popular?limit=5"
Ответ:

json
{
  "success": true,
  "data": [
    {
      "gift_id": "birthday_cake",
      "name": "Birthday Cake",
      "popularity_score": 100,
      "total_sales": 1000
    }
  ],
  "error": null
}
5. Получить коллекции
http
GET /api/v1/collections
Пример:

bash
curl http://localhost:8000/api/v1/collections
6. Получить историю цен
http
GET /api/v1/gifts/{gift_id}/price-history
Пример:

bash
curl http://localhost:8000/api/v1/gifts/birthday_cake/price-history
7. Health Check
http
GET /api/v1/health
Пример:

bash
curl http://localhost:8000/api/v1/health
Ответ:

json
{
  "status": "ok",
  "version": "1.0.0",
  "timestamp": "2026-08-13T22:00:00"
}
# Все подарки
curl http://localhost:8000/api/v1/gifts

# Детально о подарке
curl http://localhost:8000/api/v1/gifts/birthday_cake

# Поиск
curl "http://localhost:8000/api/v1/search?query=rose"

# Популярные
curl "http://localhost:8000/api/v1/popular?limit=5"

# Коллекции
curl http://localhost:8000/api/v1/collections

# История цен
curl http://localhost:8000/api/v1/gifts/birthday_cake/price-history

# Health
curl http://localhost:8000/api/v1/health
## 📝 Как загрузить:
cd ~/PycharmProjects/Gift_agregattor
nano README.md
# Вставь текст выше
git add README.md
git commit -m "Add README.md"
git push