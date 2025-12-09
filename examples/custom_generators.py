"""Использование кастомных генераторов примеров.

Демонстрирует регистрацию и использование кастомных генераторов
для автоматической генерации примеров для пользовательских типов.
"""

from datetime import datetime
from fastapi import APIRouter, FastAPI
from fastapi_openapi_plus import ExampleGenerators, query_param, path_param
from typing import NewType

# Создаем роутер
router = APIRouter()


# Пример 1: Регистрация генератора для пользовательского типа
class CustomID:
    """Пользовательский тип ID."""
    
    def __init__(self, value: str):
        self.value = value
    
    @classmethod
    def generate(cls):
        """Генерирует новый CustomID."""
        import random
        import string
        return cls("".join(random.choices(string.ascii_uppercase + string.digits, k=8)))


# Регистрируем генератор для CustomID
ExampleGenerators.register(CustomID, lambda: CustomID.generate().value)


# Пример 2: Регистрация генератора для NewType
EmailStr = NewType("EmailStr", str)

ExampleGenerators.register(EmailStr, lambda: "user@example.com")


# Пример 3: Регистрация генератора для datetime с кастомным форматом
def generate_custom_datetime():
    """Генерирует datetime в кастомном формате."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


ExampleGenerators.register(datetime, generate_custom_datetime)


# Пример 4: Использование зарегистрированных генераторов
@router.get("/custom/{custom_id}")
async def get_custom_item(
    custom_id: str = path_param(
        description="Пользовательский ID",
        type_hint=CustomID,
    ),
    email: str = query_param(
        description="Email пользователя",
        type_hint=EmailStr,
    ),
):
    """Получить элемент с пользовательским ID."""
    return {
        "custom_id": custom_id,
        "email": email,
    }


# Пример 5: Временная регистрация для конкретного эндпоинта
@router.get("/temporary")
async def temporary_endpoint():
    """Эндпоинт с временно зарегистрированным генератором."""
    # Сохраняем оригинальный генератор
    original_str_generator = ExampleGenerators._generators.get(str)
    
    # Временно переопределяем генератор для str
    ExampleGenerators.register(str, lambda: "temporary_example")
    
    try:
        # Используем временный генератор
        example = ExampleGenerators.generate_for_type(str)
        return {"example": example}
    finally:
        # Восстанавливаем оригинальный генератор
        if original_str_generator:
            ExampleGenerators.register(str, original_str_generator)
        else:
            ExampleGenerators.unregister(str)


# Пример 6: Сброс реестра (полезно для тестов)
@router.post("/reset-generators")
async def reset_generators():
    """Сбросить реестр генераторов к предустановленным значениям."""
    ExampleGenerators.reset()
    return {"message": "Generators reset to defaults"}


# Создаем приложение и подключаем роутер
app = FastAPI(title="Custom Generators Example")
app.include_router(router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)


