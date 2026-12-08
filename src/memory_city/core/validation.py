"""Shared validation and immutable JSON-compatible value helpers."""
from collections.abc import Mapping
from datetime import datetime, timezone
import math
from types import MappingProxyType
from typing import Any


def require_aware_datetime(value: datetime, field_name: str) -> None:
    if not isinstance(value, datetime):
        raise TypeError(f"{field_name} must be a datetime")
    if value.tzinfo is None or value.utcoffset() is None:
        raise ValueError(f"{field_name} must be timezone-aware")


def require_finite_number(value: float | int | None, field_name: str) -> None:
    if value is None:
        return
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{field_name} must be numeric or None")
    if not math.isfinite(value):
        raise ValueError(f"{field_name} must be finite")


def require_probability(value: float | None, field_name: str) -> None:
    require_finite_number(value, field_name)
    if value is not None and not 0.0 <= value <= 1.0:
        raise ValueError(f"{field_name} must be between 0 and 1")


def freeze_json(value: Any) -> Any:
    """Recursively freeze JSON values and reject non-JSON or non-finite data."""
    if value is None or isinstance(value, (str, bool, int)):
        return value
    if isinstance(value, float):
        if not math.isfinite(value):
            raise ValueError("JSON numbers must be finite")
        return value
    if isinstance(value, Mapping):
        if not all(isinstance(key, str) for key in value):
            raise TypeError("JSON object keys must be strings")
        return MappingProxyType({key: freeze_json(item) for key, item in value.items()})
    if isinstance(value, (list, tuple)):
        return tuple(freeze_json(item) for item in value)
    raise TypeError(f"Unsupported JSON value: {type(value).__name__}")


def freeze_json_object(value: Mapping[str, Any]) -> Mapping[str, Any]:
    if not isinstance(value, Mapping):
        raise TypeError("Expected a JSON object")
    frozen = freeze_json(value)
    if not isinstance(frozen, Mapping):
        raise TypeError("Expected a JSON object")
    return frozen


def utc_now() -> datetime:
    return datetime.now(timezone.utc)
