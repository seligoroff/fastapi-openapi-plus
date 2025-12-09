"""Использование typed helpers.

Демонстрирует использование специализированных хелперов:
- query_uuid
- path_uuid
- query_bool
- query_int
"""

from fastapi import APIRouter, FastAPI
from fastapi_openapi_plus import query_uuid, path_uuid, query_bool, query_int

# Создаем роутер
router = APIRouter()


# Пример 1: Использование UUID helpers
@router.get("/players/{playerId}/statistic")
async def get_player_statistic(
    player_id: str = path_uuid(description="Уникальный идентификатор игрока"),
    season_id: str = query_uuid(
        alias="seasonId",
        description="ID сезона для фильтрации",
    ),
    tournament_id: str = query_uuid(
        alias="tournamentId",
        description="ID турнира для фильтрации",
        default=None,
    ),
):
    """Получить статистику игрока."""
    return {
        "player_id": player_id,
        "season_id": season_id,
        "tournament_id": tournament_id,
    }


# Пример 2: Использование query_bool
@router.get("/players/{playerId}/details")
async def get_player_details(
    player_id: str = path_uuid(description="Уникальный идентификатор игрока"),
    include_stats: bool = query_bool(
        alias="includeStats",
        description="Включить детальную статистику",
        default=False,
    ),
    include_history: bool = query_bool(
        alias="includeHistory",
        description="Включить историю выступлений",
        default=True,
    ),
):
    """Получить детальную информацию об игроке."""
    return {
        "player_id": player_id,
        "include_stats": include_stats,
        "include_history": include_history,
    }


# Пример 3: Использование query_int с ограничениями
@router.get("/players")
async def list_players(
    page: int = query_int(
        alias="page",
        description="Номер страницы (начиная с 1)",
        default=1,
        ge=1,
    ),
    page_size: int = query_int(
        alias="pageSize",
        description="Размер страницы",
        default=20,
        ge=1,
        le=200,
    ),
    min_age: int = query_int(
        alias="minAge",
        description="Минимальный возраст игрока",
        default=18,
        ge=16,
        le=50,
    ),
):
    """Получить список игроков с пагинацией."""
    return {
        "page": page,
        "page_size": page_size,
        "min_age": min_age,
    }


# Создаем приложение и подключаем роутер
app = FastAPI(title="Typed Helpers Example")
app.include_router(router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)


