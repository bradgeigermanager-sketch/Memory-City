"""Canonical JSON serialization and versioned interchange envelopes."""
from dataclasses import dataclass, fields, is_dataclass
from datetime import datetime
from enum import Enum
from types import MappingProxyType
from typing import Any, Mapping
from uuid import UUID

from memory_city.core.validation import freeze_json_object


@dataclass(frozen=True)
class SerializationEnvelope:
    object_type: str
    schema_version: str
    data: Mapping[str, Any]

    def __post_init__(self):
        if not self.object_type.strip() or not self.schema_version.strip():
            raise ValueError("object_type and schema_version are required")
        object.__setattr__(self, "data", freeze_json_object(self.data))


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


def make_envelope(value: Any, object_type: str, schema_version: str = "3.2") -> SerializationEnvelope:
    payload = to_json_value(value)
    if not isinstance(payload, dict):
        raise TypeError("Envelope payload must serialize to a JSON object")
    return SerializationEnvelope(
        object_type=object_type,
        schema_version=schema_version,
        data=payload,
    )


def dumps(value: Any, *, indent: int | None = 2) -> str:
    import json
    return json.dumps(to_json_value(value), indent=indent, ensure_ascii=False, allow_nan=False)
