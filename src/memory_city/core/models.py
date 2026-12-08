"""Persistence-independent canonical domain objects."""
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Mapping
from uuid import UUID

from memory_city.core.enums import (
    AccuracyScoreType, EngramStatus, MemoryEventType, RelationshipType,
    RetrievalScoreType, SourceRelationshipType, SourceType, VerificationStatus,
)
from memory_city.core.validation import (
    freeze_json_object, require_aware_datetime, require_finite_number,
    require_probability,
)


@dataclass(frozen=True)
class Engram:
    engram_id: UUID
    schema_version: str
    created_at: datetime
    current_version_id: UUID
    status: EngramStatus = EngramStatus.ACTIVE
    tags: tuple[str, ...] = ()
    extensions: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self):
        require_aware_datetime(self.created_at, "created_at")
        if not self.schema_version.strip():
            raise ValueError("schema_version cannot be empty")
        object.__setattr__(self, "tags", tuple(self.tags))
        object.__setattr__(self, "extensions", freeze_json_object(self.extensions))


@dataclass(frozen=True)
class EngramVersion:
    version_id: UUID
    engram_id: UUID
    version_number: int
    content: Mapping[str, Any]
    created_at: datetime
    change_reason: str
    derived_from_version_id: UUID | None = None
    extensions: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self):
        if isinstance(self.version_number, bool) or not isinstance(self.version_number, int) or self.version_number < 1:
            raise ValueError("version_number must be a positive integer")
        if not self.change_reason.strip():
            raise ValueError("change_reason cannot be empty")
        require_aware_datetime(self.created_at, "created_at")
        object.__setattr__(self, "content", freeze_json_object(self.content))
        object.__setattr__(self, "extensions", freeze_json_object(self.extensions))


@dataclass(frozen=True)
class SourceRecord:
    """Stable identity for an information source, not a particular snapshot."""
    source_id: UUID
    source_type: SourceType
    canonical_name: str
    created_at: datetime
    canonical_uri: str | None = None
    publisher: str | None = None
    attribution: str | None = None
    extensions: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self):
        require_aware_datetime(self.created_at, "created_at")
        if not self.canonical_name.strip():
            raise ValueError("canonical_name cannot be empty")
        object.__setattr__(self, "extensions", freeze_json_object(self.extensions))


@dataclass(frozen=True)
class SourceVersion:
    """A captured source snapshot/version; identity is separate from source."""
    source_version_id: UUID
    source_id: UUID
    captured_at: datetime
    version_label: str | None = None
    content_uri: str | None = None
    content_hash: str | None = None
    media_type: str | None = None
    retrieval_status: str | None = None
    extensions: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self):
        require_aware_datetime(self.captured_at, "captured_at")
        object.__setattr__(self, "extensions", freeze_json_object(self.extensions))


@dataclass(frozen=True)
class SourceRelationship:
    relationship_id: UUID
    source_id: UUID
    target_source_id: UUID
    relationship_type: SourceRelationshipType
    created_at: datetime
    evidence_reference: str | None = None
    extensions: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self):
        require_aware_datetime(self.created_at, "created_at")
        if self.source_id == self.target_source_id:
            raise ValueError("A source cannot have a relationship to itself")
        object.__setattr__(self, "extensions", freeze_json_object(self.extensions))


@dataclass(frozen=True)
class ProvenanceRecord:
    provenance_id: UUID
    engram_id: UUID
    source_type: SourceType
    acquisition_method: str
    acquired_at: datetime
    recorded_at: datetime
    source_id: UUID | None = None
    source_version_id: UUID | None = None
    original_reference: str | None = None
    lineage_source_ids: tuple[UUID, ...] = ()
    limitations: tuple[str, ...] = ()
    extensions: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self):
        require_aware_datetime(self.acquired_at, "acquired_at")
        require_aware_datetime(self.recorded_at, "recorded_at")
        if self.source_version_id is not None and self.source_id is None:
            raise ValueError("source_version_id requires source_id")
        object.__setattr__(self, "lineage_source_ids", tuple(self.lineage_source_ids))
        object.__setattr__(self, "limitations", tuple(self.limitations))
        object.__setattr__(self, "extensions", freeze_json_object(self.extensions))


@dataclass(frozen=True)
class EvidenceRecord:
    evidence_id: UUID
    evidence_type: str
    collected_at: datetime
    source_id: UUID | None = None
    source_version_id: UUID | None = None
    content_reference: str | None = None
    independence_group: str | None = None
    supports_engram_ids: tuple[UUID, ...] = ()
    contradicts_engram_ids: tuple[UUID, ...] = ()
    derived_from_evidence_ids: tuple[UUID, ...] = ()
    limitations: tuple[str, ...] = ()
    extensions: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self):
        require_aware_datetime(self.collected_at, "collected_at")
        if self.source_version_id is not None and self.source_id is None:
            raise ValueError("source_version_id requires source_id")
        if set(self.supports_engram_ids) & set(self.contradicts_engram_ids):
            raise ValueError("Evidence cannot both support and contradict the same Engram in one assertion")
        object.__setattr__(self, "supports_engram_ids", tuple(self.supports_engram_ids))
        object.__setattr__(self, "contradicts_engram_ids", tuple(self.contradicts_engram_ids))
        object.__setattr__(self, "derived_from_evidence_ids", tuple(self.derived_from_evidence_ids))
        object.__setattr__(self, "limitations", tuple(self.limitations))
        object.__setattr__(self, "extensions", freeze_json_object(self.extensions))


@dataclass(frozen=True)
class AccuracyAssessment:
    assessment_id: UUID
    engram_id: UUID
    assessed_at: datetime
    assessor: str
    method: str
    verification_status: VerificationStatus
    accuracy_score: float | None = None
    accuracy_score_type: AccuracyScoreType | None = None
    evidence_ids: tuple[UUID, ...] = ()
    limitations: tuple[str, ...] = ()
    extensions: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self):
        require_aware_datetime(self.assessed_at, "assessed_at")
        require_probability(self.accuracy_score, "accuracy_score")
        if self.accuracy_score is None and self.accuracy_score_type is not None:
            raise ValueError("accuracy_score_type requires accuracy_score")
        if self.accuracy_score is not None and self.accuracy_score_type is None:
            raise ValueError("A numerical accuracy score requires an explicit score type")
        if self.verification_status == VerificationStatus.UNKNOWN and self.accuracy_score is not None:
            raise ValueError("Unknown accuracy cannot carry a numerical score")
        object.__setattr__(self, "evidence_ids", tuple(self.evidence_ids))
        object.__setattr__(self, "extensions", freeze_json_object(self.extensions))
        object.__setattr__(self, "limitations", tuple(self.limitations))
        object.__setattr__(self, "extensions", freeze_json_object(self.extensions))


@dataclass(frozen=True)
class MemoryEvent:
    event_id: UUID
    engram_id: UUID
    event_type: MemoryEventType
    timestamp: datetime
    actor: str
    context: Mapping[str, Any] = field(default_factory=dict)
    input_references: tuple[UUID, ...] = ()
    output_references: tuple[UUID, ...] = ()
    previous_event_id: UUID | None = None
    extensions: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self):
        require_aware_datetime(self.timestamp, "timestamp")
        if not self.actor.strip():
            raise ValueError("actor cannot be empty")
        object.__setattr__(self, "context", freeze_json_object(self.context))
        object.__setattr__(self, "input_references", tuple(self.input_references))
        object.__setattr__(self, "output_references", tuple(self.output_references))
        object.__setattr__(self, "extensions", freeze_json_object(self.extensions))


@dataclass(frozen=True)
class RetrievalResult:
    retrieval_id: UUID
    query: str
    candidate_engram_ids: tuple[UUID, ...]
    retrieved_at: datetime
    retrieval_method: str
    model_version: str
    retrieval_score: float | None = None
    retrieval_score_type: RetrievalScoreType | None = None
    selected_engram_id: UUID | None = None
    retrieved_version_id: UUID | None = None
    uncertainty: Mapping[str, Any] = field(default_factory=dict)
    extensions: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self):
        require_aware_datetime(self.retrieved_at, "retrieved_at")
        require_finite_number(self.retrieval_score, "retrieval_score")
        if self.retrieval_score is None and self.retrieval_score_type is not None:
            raise ValueError("retrieval_score_type requires retrieval_score")
        if self.retrieval_score is not None and self.retrieval_score_type is None:
            raise ValueError("A retrieval score requires an explicit score type")
        if self.retrieval_score_type == RetrievalScoreType.PROBABILITY:
            require_probability(self.retrieval_score, "retrieval_score")
        candidates = tuple(self.candidate_engram_ids)
        if self.selected_engram_id is not None and self.selected_engram_id not in candidates:
            raise ValueError("selected_engram_id must be included in candidate_engram_ids")
        object.__setattr__(self, "candidate_engram_ids", candidates)
        object.__setattr__(self, "uncertainty", freeze_json_object(self.uncertainty))
        object.__setattr__(self, "extensions", freeze_json_object(self.extensions))


@dataclass(frozen=True)
class MemoryRelationship:
    relationship_id: UUID
    source_engram_id: UUID
    target_engram_id: UUID
    relationship_type: RelationshipType
    created_at: datetime
    evidence_ids: tuple[UUID, ...] = ()
    confidence: float | None = None
    extensions: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self):
        require_aware_datetime(self.created_at, "created_at")
        require_probability(self.confidence, "confidence")
        if self.source_engram_id == self.target_engram_id:
            raise ValueError("Self-relationships require an explicit relationship type and rationale")
        object.__setattr__(self, "evidence_ids", tuple(self.evidence_ids))
