"""Базовое использование fastapi-openapi-plus.

Демонстрирует использование основных хелперов для параметров:
- query_param
- path_param
- body_param
"""

from fastapi import APIRouter, FastAPI
from fastapi_openapi_plus import query_param, path_param, body_param

# Создаем роутер
router = APIRouter()

# Пример 1: Использование path_param и query_param
@router.get("/items/{item_id}")
async def get_item(
    item_id: int = path_param(
        description="Уникальный идентификатор элемента",
        type_hint=int,
    ),
    page: int = query_param(
        description="Номер страницы",
        alias="page",
        default=1,
        type_hint=int,
    ),
    page_size: int = query_param(
        description="Размер страницы",
        alias="pageSize",
        default=20,
        type_hint=int,
        ge=1,
        le=100,
    ),
):
    """Получить элемент по ID с пагинацией."""
    return {
        "item_id": item_id,
        "page": page,
        "page_size": page_size,
    }


# Пример 2: Использование body_param
@router.post("/items")
async def create_item(
    item: dict = body_param(
        description="Данные элемента для создания",
        type_hint=dict,
    ),
):
    """Создать новый элемент."""
    return {"item": item, "status": "created"}


# Пример 3: Использование с явными examples
@router.put("/items/{item_id}")
async def update_item(
    item_id: int = path_param(
        description="Уникальный идентификатор элемента",
        type_hint=int,
    ),
    item: dict = body_param(
        description="Обновленные данные элемента",
        examples=[{"value": {"name": "Updated Item", "price": 99.99}}],
    ),
):
    """Обновить элемент."""
    return {"item_id": item_id, "item": item, "status": "updated"}


# Создаем приложение и подключаем роутер
app = FastAPI(title="Basic Usage Example")
app.include_router(router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)


