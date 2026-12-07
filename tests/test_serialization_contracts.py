from datetime import datetime, timezone
from uuid import uuid4

import pytest

from memory_city.core.enums import RetrievalScoreType, SourceType
from memory_city.core.models import RetrievalResult, SourceRecord
from memory_city.core.serialization import make_envelope, to_json_value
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
