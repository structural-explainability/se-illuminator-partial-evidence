# DECISIONS

<!-- markdownlint-disable MD024 -->

Architectural decisions for `se-illuminator-partial-evidence`.

This document records current load-bearing decisions, rationale, and consequences.

---

## PE-D-0001: Domain applications own scientific meaning

### Date recorded

2026-12-20

### Decision

SE Partial Evidence Illuminator compares supplied completions and divergence witnesses.
Domain applications retain ownership of definitions, calculations, evidence, assumptions, evaluation criteria, proofs, and interpretations.

### Rationale

Different disciplines can share ways to compare structures and explore evidence while assigning different meanings to the relationships they study.

### Consequences

Views must distinguish observations, assumptions, computed results, computational evidence, formal proofs, interpretations, and recommendations.
Witness identifiers must refer to the same step across completions.
A nonempty witness set for every completion does not imply a nonempty intersection.

---

## PE-D-0002: Prefer standalone interactive HTML for initial investigations

### Date recorded

2026-12-20

### Decision

The illuminator uses SE Illumination Kit to generate standalone HTML.
Static figures remain a prospective publication format.

### Rationale

A browser-readable artifact can give a domain professional a direct way to investigate an example and revisit the evidence behind it.

### Consequences

Designs should include accessible tabular alternatives and preserve provenance for reproduction.
No rendering library has been selected.

---

## PE-D-0003: Retain the shared Python workflow

### Date recorded

2026-12-20

### Decision

The project retains Python 3.15, uv, Hatchling, Hatch VCS, and the configured quality checks.
Zensical and mkdocstrings remain the documentation tools.

### Rationale

The shared workflow keeps development, packaging, and documentation consistent with other SE Python projects.

### Consequences

SE Illumination Kit is the sole direct runtime dependency.
API documentation draws on source docstrings when public interfaces exist.

<!-- markdownlint-enable MD024 -->
