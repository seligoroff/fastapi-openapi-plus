"""Pytest конфигурация и фикстуры для тестов fastapi-openapi-plus.

Фикстуры для изоляции тестов и переиспользования кода в тестах.
"""

import warnings

import pytest

from fastapi_openapi_plus.generators import ExampleGenerators

# Подавляем DeprecationWarning от FastAPI для example параметра
# Это известная проблема FastAPI - они показывают warning, но example= 
# все еще работает и это правильный формат для OpenAPI 3.0
# GPT-5 рекомендовал использовать example= вместо examples=[{"value": ...}]
warnings.filterwarnings(
    "ignore",
    message=".*`example` has been deprecated.*",
    category=DeprecationWarning,
    module="fastapi",
)


@pytest.fixture
def reset_generators():
    """Фикстура для сброса генераторов перед и после теста.
    
    Обеспечивает изоляцию тестов, так как ExampleGenerators является
    глобальным shared state. Используется явно в тестах, которые
    требуют чистого состояния генераторов.
    
    Пример:
        ```python
        def test_my_feature(reset_generators):
            # Генераторы автоматически сброшены перед тестом
            # и восстановлены после теста
            pass
        ```
    """
    # Сохраняем состояние перед тестом
    ExampleGenerators.reset()
    
    yield
    
    # Восстанавливаем состояние после теста
    ExampleGenerators.reset()


@pytest.fixture
def clean_generators():
    """Фикстура для очистки генераторов в тестах.
    
    Используется, когда нужно явно сбросить генераторы в тесте.
    """
    ExampleGenerators.reset()
    yield
    ExampleGenerators.reset()

