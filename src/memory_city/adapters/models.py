from dataclasses import dataclass, field
from typing import Any, Mapping
from uuid import UUID

from memory_city.core.validation import freeze_json_object


@dataclass(frozen=True)
class Adapter:
    adapter_id: UUID
    name: str
    adapter_type: str
    version: str
    input_schema: Mapping[str, Any]
    output_schema: Mapping[str, Any]
    transformation_method: str
    parameters: Mapping[str, Any] = field(default_factory=dict)
    extensions: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self):
        if not self.name.strip() or not self.version.strip():
            raise ValueError("Adapter name and version are required")
        object.__setattr__(self, "input_schema", freeze_json_object(self.input_schema))
        object.__setattr__(self, "output_schema", freeze_json_object(self.output_schema))
        object.__setattr__(self, "parameters", freeze_json_object(self.parameters))
        object.__setattr__(self, "extensions", freeze_json_object(self.extensions))
