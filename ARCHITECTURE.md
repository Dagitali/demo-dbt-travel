<!--
ARCHITECTURE.md
demo-dbt-travel

Copyright © 2026 Dagitali LLC. All rights reserved.

System context, component ownership and execution boundaries.

Responsibilities
- Map source components to their responsibilities.
- Describe data flow, consumer ownership and sources of truth.

Maintainer Notes
- Keep behavior and documentation aligned with canonical project sources.
-->

# Architecture

- [System Context](#system-context)
- [Component Ownership](#component-ownership)
- [Execution and Trust Boundaries](#execution-and-trust-boundaries)
- [Sources of Truth](#sources-of-truth)

This repository owns the shared `travel_analytics` dbt package and an offline DuckDB fixture
harness.  Consumers own orchestration, credentials and warehouse profiles.
[Design][design guidance] explains the choices; [configuration][configuration reference] describes
the execution inputs.

## System Context

```mermaid
flowchart LR
    fixture[Synthetic fixture] --> harness[Standalone Python harness]
    harness --> raw[raw.weather]
    raw --> staging[stg_weather]
    staging --> facts[fct_weather_risk]
    facts --> mart[mart_airport_day]
    source[Reviewed Git commit] --> exporter[Deterministic source export]
    exporter --> consumers[Consumer local dbt packages]
```

## Component Ownership

| Component | Source | Responsibility |
| --- | --- | --- |
| Fixture | `fixtures/weather.json` | Synthetic weather observations |
| Harness | `scripts/demo.py` | Populate raw data and execute dbt offline |
| Models | `models/` | Staging, risk screening and airport-day aggregation |
| Contracts | `models/schema.yml`, `tests/` | Sources, uniqueness, reconciliation and metrics |
| Exporter | `scripts/export_package.py` | Export committed package paths and a checksum pin |
| Release Gate | `scripts/check_release.py` | Align canonical, dbt and locked versions and records |
| Regression Tests | `qa/` | Isolated replay, export and release checks |
| Installation Tests | `qa/e2e/`, `qa/conftest.py` | Consume selected source artifacts outside the checkout |
| Runtime Inventory | `.make/evidence.mk`, locked `sbom` group | Inspect runtime dependencies using isolated generation tools |
| Contributor Interface | `Makefile`, `.make/` | Explicit setup and read-only quality gates |
| Hosted Automation | `.github/` | CI, tagged delivery and optional dependency auditing |

## Execution and Trust Boundaries

The harness creates synthetic `raw.weather` data, then builds the selected fixture partition.
Incremental replacement removes rows deleted upstream.  The staging view reads the consumer-owned
raw relation; SQL never fetches weather data.

Exports contain only the license, dbt project configuration, models and SQL tests.  They exclude the
harness, profiles, fixtures, credentials and orchestration code.  The exporter requires a full
immutable commit and reads committed content through `git archive`; working-tree edits do not enter
the bundle.  A SHA-256 checksum checks content integrity but is not a signature or independent
provenance proof.

## Sources of Truth

`pyproject.toml` owns runtime requirements, the project version and tool policy.  `uv.lock` owns the
resolved contributor environment.  `dbt_project.yml` identifies the dbt package; its version must
match the canonical project version.  [CI/CD][workflow map] documents workflow behavior and evidence
limits.

[workflow map]: CI-CD-WORKFLOWS.md
[design guidance]: DESIGN.md
[configuration reference]: docs/CONFIGURATION.md
