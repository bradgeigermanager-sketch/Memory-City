"""Canonical JSON serialization and safe, allowlisted reconstruction."""
from collections.abc import Mapping
from dataclasses import dataclass, fields, is_dataclass
from datetime import datetime
from enum import Enum
import math
import types
import typing
from typing import Any, get_args, get_origin, get_type_hints
from uuid import UUID

from memory_city.core.validation import freeze_json_object


SUPPORTED_SCHEMA_VERSIONS = frozenset({"3.2"})


@dataclass(frozen=True)
class SerializationEnvelope:
    object_type: str
    schema_version: str
    data: Mapping[str, Any]

    def __post_init__(self):
        if not isinstance(self.object_type, str) or not self.object_type.strip():
            raise ValueError("object_type is required")
        if not isinstance(self.schema_version, str) or not self.schema_version.strip():
            raise ValueError("schema_version is required")
        if self.schema_version not in SUPPORTED_SCHEMA_VERSIONS:
            raise ValueError(f"Unsupported schema version: {self.schema_version}")
        object.__setattr__(self, "data", freeze_json_object(self.data))


def _camel_case(name: str) -> str:
    head, *tail = name.split("_")
    return head + "".join(part[:1].upper() + part[1:] for part in tail)


def _snake_case(name: str) -> str:
    return "".join(("_" + char.lower()) if char.isupper() else char for char in name).lstrip("_")


def to_json_value(value: Any) -> Any:
    if isinstance(value, UUID):
        return str(value)
    if isinstance(value, datetime):
        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError("Cannot serialize a naive datetime")
        return value.isoformat()
    if isinstance(value, Enum):
        return value.value
    if isinstance(value, Mapping):
        return {str(key): to_json_value(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [to_json_value(item) for item in value]
    if is_dataclass(value) and not isinstance(value, type):
        return {_camel_case(item.name): to_json_value(getattr(value, item.name)) for item in fields(value)}
    if isinstance(value, float) and not math.isfinite(value):
        raise ValueError("JSON numbers must be finite")
    if value is None or isinstance(value, (str, bool, int, float)):
        return value
    raise TypeError(f"Unsupported serialization value: {type(value).__name__}")


def _registry() -> dict[str, type]:
    from memory_city.core import models
    from memory_city.scheduling.fsrs_card import FSRSCard
    from memory_city.traces.models import MemoryTrace
    from memory_city.adapters.models import Adapter

    classes = (
        models.Engram, models.EngramVersion, models.SourceRecord,
        models.SourceVersion, models.SourceRelationship, models.ProvenanceRecord,
        models.EvidenceRecord, models.AccuracyAssessment, models.MemoryEvent,
        models.RetrievalResult, models.MemoryRelationship,
        FSRSCard, MemoryTrace, Adapter,
    )
    registry: dict[str, type] = {}
    for cls in classes:
        registry[cls.__name__] = cls
        registry[_camel_case(cls.__name__)] = cls
        registry[_snake_case(cls.__name__)] = cls
    return registry


def _coerce(value: Any, target: Any) -> Any:
    if target is Any:
        return value
    origin = get_origin(target)
    args = get_args(target)

    if origin in (typing.Union, types.UnionType):
        if value is None and type(None) in args:
            return None
        errors = []
        for candidate in args:
            if candidate is type(None):
                continue
            try:
                return _coerce(value, candidate)
            except (TypeError, ValueError) as exc:
                errors.append(exc)
        raise TypeError(f"Value does not match {target}: {errors}")

    if target is UUID:
        return value if isinstance(value, UUID) else UUID(value)
    if target is datetime:
        result = value if isinstance(value, datetime) else datetime.fromisoformat(value.replace("Z", "+00:00"))
        if result.tzinfo is None or result.utcoffset() is None:
            raise ValueError("Datetime must include a timezone")
        return result
    if isinstance(target, type) and issubclass(target, Enum):
        return value if isinstance(value, target) else target(value)

    if origin in (tuple, list):
        if not isinstance(value, (list, tuple)):
            raise TypeError("Expected an array")
        item_type = args[0] if args else Any
        items = [_coerce(item, item_type) for item in value]
        return tuple(items) if origin is tuple else items

    if origin in (dict, Mapping, typing.Mapping):
        if not isinstance(value, Mapping):
            raise TypeError("Expected an object")
        key_type, value_type = args if len(args) == 2 else (str, Any)
        return {_coerce(key, key_type): _coerce(item, value_type) for key, item in value.items()}

    if isinstance(target, type) and is_dataclass(target):
        return _construct_dataclass(value, target)
    if target in (str, int, float, bool):
        if target is int and isinstance(value, bool):
            raise TypeError("Boolean is not an integer")
        if not isinstance(value, target):
            raise TypeError(f"Expected {target.__name__}")
        return value
    return value


def _construct_dataclass(payload: Mapping[str, Any], cls: type) -> Any:
    if not isinstance(payload, Mapping):
        raise TypeError("Dataclass payload must be a JSON object")
    hints = get_type_hints(cls)
    allowed = {item.name for item in fields(cls) if item.init}
    kwargs = {}
    for key, value in payload.items():
        if not isinstance(key, str):
            raise TypeError("Object keys must be strings")
        name = _snake_case(key)
        if name not in allowed:
            raise ValueError(f"Unknown field {key!r} for {cls.__name__}")
        kwargs[name] = _coerce(value, hints.get(name, Any))
    return cls(**kwargs)


def from_json_value(value: Mapping[str, Any], expected_type: type | str) -> Any:
    """Reconstruct a registered domain object; arbitrary imports are never allowed."""
    cls = _registry().get(expected_type) if isinstance(expected_type, str) else expected_type
    if cls is None or not isinstance(cls, type) or cls not in _registry().values():
        raise ValueError(f"Unknown or unsupported object type: {expected_type!r}")
    return _construct_dataclass(value, cls)


def make_envelope(value: Any, object_type: str, schema_version: str = "3.2") -> SerializationEnvelope:
    cls = _registry().get(object_type)
    if cls is None:
        raise ValueError(f"Unknown or unsupported object type: {object_type!r}")
    if not isinstance(value, cls):
        raise TypeError(f"Envelope type {object_type!r} does not match {type(value).__name__}")
    payload = to_json_value(value)
    if not isinstance(payload, dict):
        raise TypeError("Envelope payload must serialize to a JSON object")
    return SerializationEnvelope(object_type=object_type, schema_version=schema_version, data=payload)


def from_envelope(envelope: SerializationEnvelope | Mapping[str, Any]) -> Any:
    """Check envelope version and allowlisted type before reconstructing the object."""
    if isinstance(envelope, SerializationEnvelope):
        object_type, schema_version, data = envelope.object_type, envelope.schema_version, envelope.data
    elif isinstance(envelope, Mapping):
        object_type = envelope.get("objectType")
        schema_version = envelope.get("schemaVersion")
        data = envelope.get("data")
    else:
        raise TypeError("Expected SerializationEnvelope or JSON object")
    if not isinstance(object_type, str) or not isinstance(schema_version, str) or not isinstance(data, Mapping):
        raise ValueError("Envelope requires objectType, schemaVersion, and object data")
    if schema_version not in SUPPORTED_SCHEMA_VERSIONS:
        raise ValueError(f"Unsupported schema version: {schema_version}")
    return from_json_value(data, object_type)


def dumps(value: Any, *, indent: int | None = 2) -> str:
    import json
    return json.dumps(to_json_value(value), indent=indent, ensure_ascii=False, allow_nan=False)
