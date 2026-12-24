# USFO — Universal Structural Form Ontology

USFO is an extensible, faceted ontology for classifying, representing, generating, analyzing, verifying, and exchanging structural forms.

## Repository contents

- [Ontology specification](docs/ONTOLOGY.md) — scope, principles, facets, system families, relationships, and open research questions.
- [Literature review](docs/LITERATURE_REVIEW.md) — initial evidence map and source-to-classification decisions.
- [Facet taxonomy](data/taxonomy.json) — initial taxonomy vocabulary organized by facet.
- [Normalized class registry](data/classes.json) — 500+ candidate classes with stable, machine-readable identifiers.
- [Design record schema](schema/design.schema.json) — JSON Schema for revision-aware structural design instances.

## Core principle

Structural form is multi-dimensional. Geometry, topology, structural elements, systems, load-transfer actions, materials, scale, construction, generation methods, analysis, verification, application, and interoperability are represented as distinct but related facets.

The taxonomy is intentionally extensible. No finite list can enumerate every possible geometric form, topology, hybrid system, material, or future construction method.

## Status

Research draft v0.1.0. The literature review is an initial curated review, not an exhaustive systematic review. Class membership is not evidence of structural adequacy or code compliance. Class definitions and source-level evidence still require iterative review.

## Roadmap

1. Expand the literature evidence map by structural domain.
2. Formalize class definitions, inclusion/exclusion criteria, and stable identifiers.
3. Add class-level source citations and provenance.
4. Expand JSON Schema and validate representative instances.
5. Add taxonomy consistency tests and controlled vocabulary linting.
6. Develop loss-aware IFC/CAD/solver mappings.
7. Add generation and verification algorithm contracts.
8. Build examples and conformance tests.
