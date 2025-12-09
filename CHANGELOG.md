# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Planned
- Initial release of fastapi-openapi-plus
- Support for query, path, and body parameters
- Typed helpers for common types (UUID, bool, int)
- Pre-built constants for standard parameters
- Automatic example generation via registry pattern
- Pydantic v1/v2 compatibility
- CLI audit utility (optional)

## [0.1.0] - 2025-12-08

### Added
- Core module `generators.py` with `ExampleGenerators` registry
- Module `params.py` with `query_param()`, `path_param()`, `body_param()` helpers
- Module `typed_helpers.py` with `query_uuid()`, `path_uuid()`, `query_bool()`, `query_int()`
- Module `fields.py` with `field()` helper for Pydantic v1/v2
- Module `examples.py` with `add_example_to_model()` decorator
- Module `constants.py` with pre-built constants for standard parameters
- Module `validators.py` with `validate_on_startup()` for soft validation
- Module `cli.py` with `audit` command for documentation checking
- Full test coverage (>= 90%)
- Documentation and examples

### Fixed
- Proper handling of `type_hint` parameter in `path_param()` and `query_param()`
- Pydantic v2 compatibility with `model.model_rebuild()` call
- UUID registration using `UUID` type instead of `uuid4().__class__`
- Removal of `alias` parameter from `path_uuid()` and `path_param()`
- Type normalization for `Optional[T]`, `Union[T, None]`, and `Annotated[T, ...]`
- Format of examples: using `example=` instead of `examples=[{"value": ...}]` for OpenAPI 3.0 compatibility
- Request body validation: checking example at content-level, not only schema-level
- Path-level parameters: now included in validation checks
- Safe model_config update for Pydantic v2 (replacing entire config instead of mutating inplace)
- Using `importlib.import_module` instead of `__import__` in CLI

### Changed
- Initial release

---

[Unreleased]: https://github.com/seligoroff/fastapi-openapi-plus/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/seligoroff/fastapi-openapi-plus/releases/tag/v0.1.0

