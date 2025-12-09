"""Интеграция с Pydantic моделями.

Демонстрирует использование:
- field() для полей Pydantic моделей
- add_example_to_model() для автоматической генерации примеров
"""

from typing import Optional
from fastapi import APIRouter, FastAPI
from pydantic import BaseModel
from fastapi_openapi_plus import field, add_example_to_model

# Создаем роутер
router = APIRouter()


# Пример 1: Использование field() для полей модели
class UserCreateModel(BaseModel):
    """Модель для создания пользователя."""
    
    name: str = field(description="Имя пользователя", type_hint=str)
    age: int = field(description="Возраст", type_hint=int, ge=0, le=120)
    email: str = field(
        description="Email пользователя",
        example="user@example.com",
    )
    is_active: bool = field(
        description="Активен ли пользователь",
        default=True,
    )


class UserResponseModel(BaseModel):
    """Модель ответа с информацией о пользователе."""
    
    id: str = field(description="Уникальный идентификатор пользователя", type_hint=str)
    name: str = field(description="Имя пользователя", type_hint=str)
    age: int = field(description="Возраст", type_hint=int)
    email: str = field(description="Email пользователя", type_hint=str)
    is_active: bool = field(description="Активен ли пользователь", type_hint=bool)


# Пример 2: Использование add_example_to_model() для автоматической генерации
class AddressModel(BaseModel):
    """Модель адреса."""
    
    street: str
    city: str
    zip_code: str


class CompanyModel(BaseModel):
    """Модель компании."""
    
    name: str
    address: AddressModel
    employee_count: int


# Автоматически генерируем примеры для моделей
add_example_to_model(AddressModel)
add_example_to_model(CompanyModel)


# Пример 3: Вложенные модели с Optional полями
class UserProfileModel(BaseModel):
    """Модель профиля пользователя."""
    
    user_id: str
    bio: Optional[str] = None
    address: Optional[AddressModel] = None


add_example_to_model(UserProfileModel)


# API эндпоинты
@router.post("/users", response_model=UserResponseModel)
async def create_user(user: UserCreateModel):
    """Создать нового пользователя."""
    # В реальном приложении здесь была бы логика создания пользователя
    return UserResponseModel(
        id="123e4567-e89b-12d3-a456-426614174000",
        name=user.name,
        age=user.age,
        email=user.email,
        is_active=user.is_active,
    )


@router.get("/users/{user_id}", response_model=UserResponseModel)
async def get_user(user_id: str):
    """Получить пользователя по ID."""
    # В реальном приложении здесь была бы логика получения пользователя
    return UserResponseModel(
        id=user_id,
        name="John Doe",
        age=30,
        email="john@example.com",
        is_active=True,
    )


@router.get("/companies/{company_id}", response_model=CompanyModel)
async def get_company(company_id: str):
    """Получить компанию по ID."""
    # В реальном приложении здесь была бы логика получения компании
    return CompanyModel(
        name="Example Corp",
        address=AddressModel(
            street="123 Main St",
            city="New York",
            zip_code="10001",
        ),
        employee_count=100,
    )


# Создаем приложение и подключаем роутер
app = FastAPI(title="Pydantic Integration Example")
app.include_router(router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)


