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

This repository owns the shared `travel_analytics` dbt source package and an offline DuckDB fixture
harness.  Consumers own orchestration, credentials and warehouse profiles.
[Design][design guidance] records the rationale; the [configuration reference] owns inputs and
command overrides.

- [System Context](#system-context)
- [Repository Architecture](#repository-architecture)
- [Execution Flow](#execution-flow)
  - [Standalone Fixture](#standalone-fixture)
  - [Source Delivery](#source-delivery)
- [Optional Integrations](#optional-integrations)
- [Automation Architecture](#automation-architecture)
- [Trust Boundaries](#trust-boundaries)
- [Change Impact and Sources of Truth](#change-impact-and-sources-of-truth)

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

## Repository Architecture

| Component | Source | Responsibility |
| --- | --- | --- |
| Fixture | `fixtures/weather.json` | Synthetic weather observations |
| Harness | `scripts/demo.py` | Populate a dedicated raw warehouse and execute dbt offline |
| Models and Contracts | `models/`, `tests/` | Staging, risk screening, aggregation and SQL/data contracts |
| Exporter | `scripts/export_package.py` | Export selected committed paths with a checksum pin |
| Release Metadata | `scripts/check_release.py` | Compare project, dbt and locked root versions using the shared history check |
| Release History | `scripts/check_release_records.py` | Validate dated records and archive links without a project installation |
| Regression Tests | `qa/` | Isolated model, export, automation and policy fixtures |
| Installation Tests | `qa/e2e/`, `qa/conftest.py` | Consume selected artifacts outside the checkout |
| Contributor Interface | `Makefile`, `.make/` | Project-selected commands and reusable orchestration |
| Hosted Automation | `.github/` | Shared setup, CI, tagged delivery and optional evidence jobs |

The shared release-history checker owns record discovery and consistency; the dbt adapter owns
metadata alignment. Native Popo CLI checks own general repository policy. Root Make variables select
these commands without coupling shared rules to dbt identifiers, interpreter paths or one consumer.
The [configuration reference] documents supported overrides.

## Execution Flow

### Standalone Fixture

1. The harness loads synthetic observations into a dedicated DuckDB warehouse, replacing its
   `raw.weather` relation.
2. dbt builds the fixture partition through staging, incremental facts and the airport-day mart.
3. SQL contracts and harness assertions verify the output. Regression fixtures separately exercise
   replay, upstream deletion and measurement correction.

Consumers provide their own raw relation and execution environment. SQL reads that relation; it does
not fetch weather data. The [testing guide] owns check selection and fixture evidence.

### Source Delivery

1. A caller selects a full immutable commit and an explicit output directory.
2. The exporter reads that commit with `git archive`, applies the configured package path/prefix
   selection and creates a deterministic compressed archive.
3. Pin metadata records repository identity, revision and the archive SHA-256.
4. Installation tests consume the exact selected bytes in a disposable dbt project. Consumers update
   their reviewed archive and pin together and validate their own migration suites.

Default exports contain `LICENSE`, `dbt_project.yml`, `models/` and `tests/`; they exclude the
harness, profiles, fixtures, credentials and orchestration code. Working-tree edits do not
enter the archive. Custom selections remain caller-owned contracts; see [source-export settings].

## Optional Integrations

Reusable Make interfaces separate preparation from execution:

- Dependency-boundary setup prepares isolated environments; verification uses an existing selection.
- Coverage reporting measures checkout scripts, including subprocess execution, with configurable
  output paths and no percentage threshold.
- Inventory setup separates the inspected runtime from generation tools; SBOM generation uses those
  prepared environments.
- Audit setup exports runtime requirements and prepares isolated tools; the audit command separately
  queries advisory services and retains a failing result.

The root Makefile selects installers, paths and commands. [Configuration][configuration reference]
and the [workflow map] own those interfaces; this architecture does not prescribe another
consumer's package manager or publication destination.

## Automation Architecture

Local commands, hooks and CI share the Make/Popo quality interfaces. Ordinary source checks use
prepared tools; regression tests write disposable fixture state. Explicit setup targets install
dependencies. Hosted jobs reuse the local setup action and declare bounded permissions and timeouts.

CI covers the configured platforms and compatibility selections. Tagged delivery selects an existing
annotated release tag, validates its source, exports once and tests that artifact. Optional
publication consumes the validated artifacts in a separate job. Triggers, exact permission scopes,
publication gates and observed-result limits remain in the [workflow map] and [release policy].

## Trust Boundaries

The standalone harness replaces synthetic raw data, so it requires a dedicated fixture warehouse.
Consumer profiles, credentials, operational data and orchestration remain in the owning consumer.
Python helpers execute from the source checkout; the deliverable remains a dbt source bundle.

A commit pin identifies selected source, and a checksum detects changed artifact bytes. Neither
establishes a signature or independent provenance proof. Runtime inventories and advisory results
provide separate evidence. Follow the [security policy] for sensitive reports and disclosure.

Local success does not establish hosted enforcement, publication or downstream migration results.
Each consumer retains its own trust, isolation and validation responsibilities.

## Change Impact and Sources of Truth

| Change | Owning Source | Review and Evidence |
| --- | --- | --- |
| Runtime, identity or tool policy | `pyproject.toml`, `uv.lock`, `requirements/lowest.txt` | Canonical metadata, lock checks and affected compatibility selections |
| dbt Package or Data Contract | `dbt_project.yml`, `models/`, `tests/`, `fixtures/` | Model/replay tests, SQL contracts and affected consumer migrations |
| Source Export | `scripts/export_package.py`, root Make defaults | Deterministic export, selected-artifact installation and consumer pin review |
| Release Identity or History | Release-check scripts and `docs/releases/` | Metadata, dated changelog, archive links and version-specific evidence |
| Shared Tooling or Automation | `Makefile`, `.make/`, `.github/` | Native policy checks, automation fixtures and relevant workflow validation |
| Copied Configuration | `upstream.json`, `.make/upstream.json` | Immutable source/adopted hashes and reviewed adaptations |
| Documentation or Policy | Maintained guides and `CONTRIBUTING.md` | Source-backed claims, local links, reference ordering and release synchronization |

[Contributing][contributing guide] owns development and release decisions; the [testing guide] owns
focused commands and evidence limits. Keep command details in those guides and change rationale in
[Design][design guidance].

[workflow map]: CI-CD-WORKFLOWS.md
[contributing guide]: CONTRIBUTING.md
[release policy]: CONTRIBUTING.md#release-policy
[design guidance]: DESIGN.md
[security policy]: SECURITY.md
[configuration reference]: docs/CONFIGURATION.md
[source-export settings]: docs/CONFIGURATION.md#source-export-configuration
[testing guide]: docs/TESTING.md
