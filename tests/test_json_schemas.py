import json
from pathlib import Path
from uuid import uuid4

import pytest

pytest.importorskip("jsonschema")
from jsonschema import Draft202012Validator, FormatChecker

SCHEMA_DIR = Path(__file__).parents[1] / "schemas"


def schema(name):
    return json.loads((SCHEMA_DIR / name).read_text(encoding="utf-8"))


def validator(name):
    return Draft202012Validator(schema(name), format_checker=FormatChecker())


def test_all_schema_files_are_valid_draft_2020_12():
    for path in SCHEMA_DIR.glob("*.schema.json"):
        Draft202012Validator.check_schema(
            json.loads(path.read_text(encoding="utf-8"))
        )


def test_source_record_validates_and_rejects_unknown_source_type():
    validate = validator("source-record.schema.json")
    record = {
        "sourceId": str(uuid4()), "sourceType": "document",
        "canonicalName": "Primary report", "createdAt": "2026-12-06T12:00:00Z",
    }
    assert validate.is_valid(record)
    assert not validate.is_valid({**record, "sourceType": "unclassified_magic"})


def test_accuracy_score_requires_declared_semantics():
    validate = validator("accuracy-assessment.schema.json")
    base = {
        "assessmentId": str(uuid4()), "engramId": str(uuid4()),
        "assessedAt": "2026-12-06T12:00:00Z", "assessor": "reviewer",
        "method": "rubric", "verificationStatus": "partially_verified",
    }
    assert validate.is_valid(base)
    assert not validate.is_valid({**base, "accuracyScore": 0.8})
    assert validate.is_valid({
        **base, "accuracyScore": 0.8, "accuracyScoreType": "rubric_normalized",
    })
    assert not validate.is_valid({
        **base, "verificationStatus": "unknown", "accuracyScore": 0.0,
        "accuracyScoreType": "estimated_probability",
    })


def test_evidence_schema_preserves_derivative_source_lineage():
    validate = validator("evidence.schema.json")
    evidence = {
        "evidenceId": str(uuid4()), "evidenceType": "published_article",
        "collectedAt": "2026-12-06T12:00:00Z",
        "derivedFromEvidenceIds": [str(uuid4())],
        "independenceGroup": "origin-report-17",
    }
    assert validate.is_valid(evidence)


def test_retrieval_score_type_controls_probability_bounds():
    validate = validator("retrieval-result.schema.json")
    record = {
        "retrievalId": str(uuid4()), "query": "example query",
        "candidateEngramIds": [str(uuid4())],
        "retrievedAt": "2026-12-06T12:00:00Z",
        "retrievalMethod": "baseline", "modelVersion": "0.1",
        "retrievalScore": 12.75, "retrievalScoreType": "similarity",
    }
    assert validate.is_valid(record)
    probability = {**record, "retrievalScore": 0.7, "retrievalScoreType": "probability"}
    assert validate.is_valid(probability)
    assert not validate.is_valid({
        **probability, "retrievalScore": 1.2,
    })



def test_numeric_accuracy_score_rejects_null_or_unknown_score_type():
    validate = validator("accuracy-assessment.schema.json")
    base = {
        "assessmentId": str(uuid4()), "engramId": str(uuid4()),
        "assessedAt": "2026-12-06T12:00:00Z", "assessor": "reviewer",
        "method": "rubric", "verificationStatus": "partially_verified",
    }
    assert not validate.is_valid({**base, "accuracyScore": 0.8, "accuracyScoreType": None})
    assert not validate.is_valid({**base, "accuracyScore": 0.8, "accuracyScoreType": "unknown"})
    assert validate.is_valid({**base, "accuracyScore": 0.8, "accuracyScoreType": "rubric_normalized"})
