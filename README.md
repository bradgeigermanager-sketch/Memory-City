# Memory City

Memory City explores memory as a structured, evolving information system. The repository contains historical experiments and a new, isolated v3.2 domain-model foundation.

## v3.2 design principles

- An **Engram** is a stable identity for remembered information; content changes create immutable versions.
- **Provenance** records how information was acquired and is not overwritten by later recall.
- **SourceRecord** identifies a source; **SourceVersion** identifies a captured snapshot of that source.
- **EvidenceRecord** records support, contradiction, and derivation lineage. Repeated derivative publications are not automatically independent evidence.
- **AccuracyAssessment** is distinct from subjective confidence and retrieval strength. Numerical scores require an explicit score interpretation.
- **MemoryEvent** records lifecycle operations.
- **FSRSCard**, **MemoryTrace**, and **Adapter** are separate computational objects linked to an Engram, not aliases for the Engram itself.

These are software-domain distinctions. They do not, by themselves, constitute a validated model of human neuroscience or cognition.

## Repository organization

- `src/memory_city/`: new Python package.
- `schemas/`: JSON Schema Draft 2020-12 interchange contracts.
- `tests/`: unit and schema-validation tests.
- Numbered legacy files at the repository root: preserved historical source material pending a separately reviewed migration.

## Development

Python 3.10 or later is required.

```bash
python -m venv .venv
. .venv/bin/activate
python -m pip install -e ".[dev]"
pytest
```

The JSON Schema tests use the optional `jsonschema` dependency installed by the `dev` extra.

## Status

The v3.2 package is an initial domain-model and interchange-contract baseline. It is not yet a complete persistence engine, a clinical tool, or a validated biological memory simulator. Referential integrity across records must be enforced by a repository/service layer in addition to JSON Schema validation.

No legacy source files are deleted or silently migrated by this foundation.
