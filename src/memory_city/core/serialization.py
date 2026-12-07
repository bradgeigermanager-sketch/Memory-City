"""JSON serialization helpers for immutable domain objects."""
from dataclasses import fields, is_dataclass
from datetime import datetime
from enum import Enum
from types import MappingProxyType
from typing import Any
from uuid import UUID


def to_json_value(value: Any) -> Any:
    if isinstance(value, UUID):
        return str(value)
    if isinstance(value, datetime):
        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError("Cannot serialize a naive datetime")
        return value.isoformat()
    if isinstance(value, Enum):
        return value.value
    if isinstance(value, (dict, MappingProxyType)):
        return {str(key): to_json_value(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [to_json_value(item) for item in value]
    if is_dataclass(value):
        return {
            _camel_case(item.name): to_json_value(getattr(value, item.name))
            for item in fields(value)
        }
    return value


def _camel_case(name: str) -> str:
    head, *tail = name.split("_")
    return head + "".join(part[:1].upper() + part[1:] for part in tail)


def dumps(value: Any, *, indent: int | None = 2) -> str:
    import json
    return json.dumps(to_json_value(value), indent=indent, ensure_ascii=False, allow_nan=False)
