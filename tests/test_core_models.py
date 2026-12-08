from datetime import datetime, timezone
from uuid import uuid4

import pytest

from memory_city.core.enums import (
    AccuracyScoreType, SourceRelationshipType, SourceType, VerificationStatus,
)
from memory_city.core.models import (
    AccuracyAssessment, EngramVersion, EvidenceRecord, SourceRecord,
    SourceRelationship, SourceVersion,
)
from memory_city.core.serialization import to_json_value, dumps


NOW = datetime.now(timezone.utc)


def test_nested_content_is_immutable():
    model = EngramVersion(
        version_id=uuid4(), engram_id=uuid4(), version_number=1,
        content={"nested": {"items": ["a", "b"]}},
        created_at=NOW, change_reason="initial",
    )
    with pytest.raises(TypeError):
        model.content["new"] = "value"
    with pytest.raises(TypeError):
        model.content["nested"]["new"] = "value"
    with pytest.raises(AttributeError):
        model.content["nested"]["items"].append("c")


def test_source_identity_is_distinct_from_snapshot():
    source_id = uuid4()
    source = SourceRecord(
        source_id=source_id, source_type=SourceType.DOCUMENT,
        canonical_name="Example report", created_at=NOW,
    )
    first = SourceVersion(uuid4(), source_id, NOW, version_label="v1")
    second = SourceVersion(uuid4(), source_id, NOW, version_label="v2")
    assert first.source_id == second.source_id == source.source_id
    assert first.source_version_id != second.source_version_id


def test_source_relationship_rejects_self_link():
    source_id = uuid4()
    with pytest.raises(ValueError):
        SourceRelationship(uuid4(), source_id, source_id, SourceRelationshipType.COPIES, NOW)


def test_accuracy_score_requires_interpretation():
    base = dict(
        assessment_id=uuid4(), engram_id=uuid4(), assessed_at=NOW,
        assessor="reviewer", method="rubric",
        verification_status=VerificationStatus.PARTIALLY_VERIFIED,
    )
    with pytest.raises(ValueError):
        AccuracyAssessment(**base, accuracy_score=0.8)
    result = AccuracyAssessment(
        **base, accuracy_score=0.8,
        accuracy_score_type=AccuracyScoreType.RUBRIC_NORMALIZED,
    )
    assert result.accuracy_score == 0.8


def test_unknown_accuracy_is_not_zero():
    result = AccuracyAssessment(
        assessment_id=uuid4(), engram_id=uuid4(), assessed_at=NOW,
        assessor="reviewer", method="not assessed",
        verification_status=VerificationStatus.UNKNOWN,
    )
    assert result.accuracy_score is None


def test_evidence_preserves_derivation_lineage():
    parent = uuid4()
    child = EvidenceRecord(
        evidence_id=uuid4(), evidence_type="article",
        collected_at=NOW, derived_from_evidence_ids=(parent,),
    )
    assert child.derived_from_evidence_ids == (parent,)


def test_serialization_converts_uuid_datetime_enum_and_immutable_maps():
    source = SourceRecord(
        source_id=uuid4(), source_type=SourceType.DOCUMENT,
        canonical_name="A source", created_at=NOW,
        extensions={"nested": {"x": 1}},
    )
    data = to_json_value(source)
    assert data["sourceType"] == "document"
    assert data["sourceId"] == str(source.source_id)
    assert data["createdAt"] == NOW.isoformat()
    assert data["extensions"]["nested"]["x"] == 1
    assert '"sourceType": "document"' in dumps(source)
