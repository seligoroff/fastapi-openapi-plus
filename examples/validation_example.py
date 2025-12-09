"""Пример использования инструментов валидации.

Демонстрирует использование:
- validate_on_startup() для мягкой валидации при старте
- Интеграцию с FastAPI приложением
"""

from fastapi import APIRouter, FastAPI, Query
from fastapi_openapi_plus import query_uuid, path_uuid
from fastapi_openapi_plus.validators import validate_on_startup

# Создаем роутер
router = APIRouter()


# Пример 1: Эндпоинты с полной документацией (не вызовут warnings)
@router.get("/players/{playerId}")
async def get_player(
    player_id: str = path_uuid(description="Уникальный идентификатор игрока"),
    season_id: str = query_uuid(
        alias="seasonId",
        description="ID сезона для фильтрации",
    ),
):
    """Получить игрока по ID."""
    return {
        "player_id": player_id,
        "season_id": season_id,
    }


# Пример 2: Эндпоинт с неполной документацией (вызовет warnings)
@router.get("/teams/{teamId}")
async def get_team(
    team_id: str = Query(),  # Нет description и example
    include_stats: bool = Query(),  # Нет description и example
):
    """Получить команду по ID."""
    return {
        "team_id": team_id,
        "include_stats": include_stats,
    }


# Создаем приложение и подключаем роутер
app = FastAPI(title="Validation Example")
app.include_router(router)

# Валидация при старте приложения
# Выведет warnings для эндпоинта /teams/{teamId}, но не сломает приложение
validate_on_startup(app)

if __name__ == "__main__":
    import uvicorn
    print("Starting server with validation...")
    print("Check console for validation warnings about /teams/{teamId} endpoint")
    uvicorn.run(app, host="0.0.0.0", port=8000)


