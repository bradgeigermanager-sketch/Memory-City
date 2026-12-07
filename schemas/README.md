# Memory City v3.2 JSON Schemas

These contracts use JSON Schema Draft 2020-12.

## Schema inventory

- memory-city-core.schema.json: shared vocabulary and reusable definitions.
- serialization-envelope.schema.json: versioned interchange wrapper.
- engram.schema.json and engram-version.schema.json: stable memory identity and immutable content versions.
- source-record.schema.json, source-version.schema.json, and source-relationship.schema.json: source identity, captured snapshots, and source lineage.
- provenance.schema.json: acquisition history.
- evidence.schema.json: supporting, contradicting, and derivative evidence.
- accuracy-assessment.schema.json: evidence-based assessment with explicitly typed score semantics.
- memory-event.schema.json: lifecycle event history.
- memory-relationship.schema.json: relationships among memories.
- retrieval-result.schema.json: algorithm output, not truth assessment.
- fsrs-card.schema.json: scheduling state.
- memory-trace.schema.json: algorithm-specific retrieval representation.
- adapter.schema.json: representation transformation metadata.

## Important distinctions

A SourceRecord identifies a source. A SourceVersion identifies a particular captured state of that source. Evidence records can point to both. A derivative source should retain its relationship to its origin; multiple derivative publications do not automatically constitute independent corroboration.

An AccuracyAssessment score is optional. If present, its accuracyScoreType is mandatory. estimated_probability, rubric_normalized, expert_rating_normalized, and empirical_proportion have different interpretations and must not be interchanged.

A RetrievalResult score is model-specific and may be a ranking or similarity score. It is not constrained to a probability range and is not an accuracy score.

The serialization envelope carries objectType and schemaVersion around an object's serialized data. This permits object schemas to evolve independently from the software release.

## Validation boundaries

JSON Schema validates object shape and local constraints. Application services must additionally validate UUID references, source/version ownership, event ordering, evidence lineage, and transaction-level invariants.

Schema validation does not establish factual truth, source reliability, or scientific validity.
