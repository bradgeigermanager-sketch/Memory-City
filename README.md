# Memory City

Memory City is a modular software and conceptual model for representing memory through linked chemical and conceptual views, lifecycle stages, translation bridges, feedback loops, failure modes, corrective mechanisms, adapters, external integrations, scenario quests and an application engine.

The current source collection contains a large set of numbered code files (for example, `code (1).py` through `code (77).py`). These filenames are retained to preserve source identity and history. A reader-facing portal maps them to descriptive titles and curated subject areas without renaming or rewriting the original files.

## Start here

- [Memory City v3.1 overview and run instructions](code.md)
- [Project configuration and dependencies](code.toml)
- [Core types and Engram data model](code%20(1).py)
- [Five-stage lifecycle overview](code%20(11).py)
- [Unified memory engine](code%20(57).py)
- [Integration test suite](code%20(77).py)

## Repository portal

A searchable, source-linked reading portal is generated from the repository contents in CI. The preview is uploaded as a workflow artifact for review:

- [Portal metadata and curated titles](.repository-portal.yml)
- [Portal generator](scripts/build_repository_portal.py)
- [Preview workflow](.github/workflows/repository-portal-preview.yml)

The portal is currently preview-only. GitHub Pages is not enabled for this repository, so this pilot does not attempt public deployment.

## Model outline

The repository's own overview describes these areas:

1. Chemical representation and synaptic mechanisms.
2. Conceptual memory types, narrative structures and metacognition.
3. Five stages: intake, workbench, welding, transfer and reassembly.
4. Six bridges connecting representations.
5. Four feedback loops.
6. Failure modes ("glitches") and corrective mechanisms ("fixes").
7. Translation engine and adapters.
8. External repository integrations.
9. Scenario quests, technology progression and application engine.

These are the project's documented model elements, not an independent scientific validation of the assumptions or equations. Treat biological analogies, formulas, proxy integrations and tests according to their actual evidence and implementation status.

## Provenance and maturity

- Source files remain authoritative; the portal is a derived presentation layer.
- Descriptive titles are curated from inspected module headers and content.
- Numbered files and legacy/alternate modules are retained, not silently merged or deleted.
- The portal displays code and shell scripts as escaped text; it does not execute them.
- A successful portal build verifies generation and file hashes, not scientific correctness or application-level test coverage.
