from dataclasses import dataclass, field
from typing import Any, Mapping
from uuid import UUID

from memory_city.core.validation import freeze_json_object


@dataclass(frozen=True)
class MemoryTrace:
    trace_id: UUID
    engram_id: UUID
    representation_type: str
    encoding_method: str
    encoding_version: str
    feature_data: Mapping[str, Any]
    metadata: Mapping[str, Any] = field(default_factory=dict)
    extensions: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self):
        object.__setattr__(self, "feature_data", freeze_json_object(self.feature_data))
        object.__setattr__(self, "metadata", freeze_json_object(self.metadata))
        object.__setattr__(self, "extensions", freeze_json_object(self.extensions))
