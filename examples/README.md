# Примеры использования fastapi-openapi-plus

Эта директория содержит примеры использования библиотеки `fastapi-openapi-plus` для различных сценариев.

## Примеры

### 1. `basic_usage.py` - Базовое использование

Демонстрирует использование основных хелперов для параметров:
- `query_param` - для query параметров
- `path_param` - для path параметров
- `body_param` - для body параметров

**Запуск:**
```bash
python examples/basic_usage.py
```

**Доступ:** http://localhost:8000/docs

### 2. `typed_helpers.py` - Typed helpers

Демонстрирует использование специализированных хелперов:
- `query_uuid` - для UUID query параметров
- `path_uuid` - для UUID path параметров
- `query_bool` - для boolean query параметров
- `query_int` - для integer query параметров с ограничениями

**Запуск:**
```bash
python examples/typed_helpers.py
```

**Доступ:** http://localhost:8000/docs

### 3. `pydantic_integration.py` - Интеграция с Pydantic

Демонстрирует использование:
- `field()` - для полей Pydantic моделей с автогенерацией примеров
- `add_example_to_model()` - для автоматической генерации примеров для моделей

**Запуск:**
```bash
python examples/pydantic_integration.py
```

**Доступ:** http://localhost:8000/docs

### 4. `custom_generators.py` - Кастомные генераторы

Демонстрирует регистрацию и использование кастомных генераторов примеров:
- Регистрация генераторов для пользовательских типов
- Временная регистрация генераторов
- Сброс реестра генераторов

**Запуск:**
```bash
python examples/custom_generators.py
```

**Доступ:** http://localhost:8000/docs

### 5. `validation_example.py` - Инструменты валидации

Демонстрирует использование `validate_on_startup()` для мягкой валидации OpenAPI документации:
- Валидация при старте приложения
- Вывод warnings при неполной документации
- Приложение не ломается при проблемах

**Запуск:**
```bash
python examples/validation_example.py
```

**Примечание:** Проверьте консоль на наличие warnings о неполной документации для эндпоинта `/teams/{teamId}`.

## Требования

Для запуска примеров необходимо установить зависимости:

```bash
pip install fastapi uvicorn
```

Или установить библиотеку с dev зависимостями:

```bash
pip install -e ".[dev]"
```

## Использование CLI audit

Для проверки документации примеров можно использовать CLI audit:

```bash
# Проверка через импорт приложения
python -m fastapi_openapi_plus audit "examples.basic_usage:app"

# Проверка через OpenAPI URL (после запуска сервера)
python -m fastapi_openapi_plus audit --openapi-url http://localhost:8000/openapi.json

# Сохранение отчета
python -m fastapi_openapi_plus audit "examples.basic_usage:app" -o report.json
```

## Дополнительная информация

Для получения дополнительной информации см.:
- [README.md](../README.md) - основная документация
- [API Reference](../README.md#api-reference) - справочник по API


