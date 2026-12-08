from datetime import datetime, timezone
from uuid import uuid4

import pytest

from memory_city.core.enums import MemoryEventType, RetrievalScoreType, SourceType
from memory_city.core.models import MemoryEvent, RetrievalResult, SourceRecord
from memory_city.core.serialization import from_envelope, from_json_value, make_envelope, to_json_value
from memory_city.scheduling.fsrs_card import FSRSCard


NOW = datetime.now(timezone.utc)


def test_serialization_envelope_carries_object_and_schema_versions():
    source = SourceRecord(
        source_id=uuid4(), source_type=SourceType.DOCUMENT,
        canonical_name="A source", created_at=NOW,
    )
    envelope = make_envelope(source, "source_record", "3.2")
    payload = to_json_value(envelope)
    assert payload["objectType"] == "source_record"
    assert payload["schemaVersion"] == "3.2"
    assert payload["data"]["sourceId"] == str(source.source_id)


def test_retrieval_score_can_be_a_finite_ranking_score_outside_zero_to_one():
    result = RetrievalResult(
        retrieval_id=uuid4(), query="q", candidate_engram_ids=(uuid4(),),
        retrieved_at=NOW, retrieval_method="ranker", model_version="v1",
        retrieval_score=12.75, retrieval_score_type=RetrievalScoreType.SIMILARITY,
    )
    assert result.retrieval_score == 12.75


def test_probability_retrieval_score_must_be_between_zero_and_one():
    with pytest.raises(ValueError):
        RetrievalResult(
            retrieval_id=uuid4(), query="q", candidate_engram_ids=(uuid4(),),
            retrieved_at=NOW, retrieval_method="ranker", model_version="v1",
            retrieval_score=1.2, retrieval_score_type=RetrievalScoreType.PROBABILITY,
        )


def test_retrieval_score_requires_interpretation():
    with pytest.raises(ValueError):
        RetrievalResult(
            retrieval_id=uuid4(), query="q", candidate_engram_ids=(uuid4(),),
            retrieved_at=NOW, retrieval_method="ranker", model_version="v1",
            retrieval_score=0.8,
        )


def test_non_finite_retrieval_score_is_rejected():
    with pytest.raises(ValueError):
        RetrievalResult(
            retrieval_id=uuid4(), query="q", candidate_engram_ids=(uuid4(),),
            retrieved_at=NOW, retrieval_method="ranker", model_version="v1",
            retrieval_score=float("nan"), retrieval_score_type=RetrievalScoreType.SIMILARITY,
        )


def test_fsrs_parameters_reject_non_finite_values():
    with pytest.raises(ValueError):
        FSRSCard(
            card_id=uuid4(), engram_id=uuid4(),
            scheduler_name="FSRS", scheduler_version="1",
            difficulty=float("inf"),
        )



def test_json_round_trip_reconstructs_uuid_enum_and_datetime():
    source = SourceRecord(
        source_id=uuid4(), source_type=SourceType.DOCUMENT,
        canonical_name="Round trip", created_at=NOW,
    )
    restored = from_json_value(to_json_value(source), "source_record")
    assert restored == source
    assert restored.source_type is SourceType.DOCUMENT


def test_envelope_round_trip_preserves_nested_extensions():
    event = MemoryEvent(
        event_id=uuid4(), engram_id=uuid4(),
        event_type=MemoryEventType.REINTERPRETED, timestamp=NOW,
        actor="test", context={"operation": "review"},
        extensions={"vendor": {"flags": ["a", "b"]}},
    )
    restored = from_envelope(make_envelope(event, "memory_event"))
    assert restored == event
    assert restored.extensions["vendor"]["flags"] == ("a", "b")


def test_reconstruction_rejects_unknown_fields_and_object_types():
    with pytest.raises(ValueError, match="Unknown field"):
        from_json_value({"unexpected": True}, "source_record")
    with pytest.raises(ValueError, match="Unknown or unsupported"):
        from_json_value({}, "untrusted.module.Class")


def test_envelope_rejects_unsupported_schema_version():
    source = SourceRecord(
        source_id=uuid4(), source_type=SourceType.DOCUMENT,
        canonical_name="Version test", created_at=NOW,
    )
    with pytest.raises(ValueError, match="Unsupported schema version"):
        make_envelope(source, "source_record", "99.0")


def test_extension_data_is_deeply_immutable():
    source = SourceRecord(
        source_id=uuid4(), source_type=SourceType.DOCUMENT,
        canonical_name="Immutable", created_at=NOW,
        extensions={"nested": {"values": [1, 2]}},
    )
    with pytest.raises(TypeError):
        source.extensions["new"] = "blocked"
    with pytest.raises(TypeError):
        source.extensions["nested"]["new"] = "blocked"



def test_envelope_rejects_mismatched_object_type():
    source = SourceRecord(
        source_id=uuid4(), source_type=SourceType.DOCUMENT,
        canonical_name="Type mismatch", created_at=NOW,
    )
    with pytest.raises(TypeError, match="does not match"):
        make_envelope(source, "memory_event")


def test_generic_json_serialization_rejects_non_finite_numbers():
    with pytest.raises(ValueError, match="finite"):
        to_json_value({"score": float("nan")})
