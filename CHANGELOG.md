<!--
CHANGELOG.md
demo-dbt-travel

Copyright © 2026 Dagitali LLC. All rights reserved.

Concise versioned history and pending user-visible changes.

Responsibilities
- Keep agreed releases dated and preserve their historical scope.
- Link detailed compatibility and evidence through the release archive.

Maintainer Notes
- Keep behavior and documentation aligned with canonical project sources.
-->

# Changelog

Versioned changes are summarized here; the [release archive][release notes archive] contains
compatibility, validation and recovery details.

- [Unreleased](#unreleased)
- [\[0.1.5\] - 2026-12-11](#015---2026-12-11)
  - [Changed](#changed)
- [\[0.1.4\] - 2026-12-11](#014---2026-12-11)
  - [Fixed](#fixed)
- [\[0.1.3\] - 2026-12-11](#013---2026-12-11)
  - [Fixed](#fixed-1)
  - [Changed](#changed-1)
- [\[0.1.2\] - 2026-12-11](#012---2026-12-11)
- [\[0.1.1\] - 2026-12-11](#011---2026-12-11)
- [\[0.0.0\] - 2026-12-11](#000---2026-12-11)
  - [Added](#added)
  - [Changed](#changed-2)

## Unreleased

No unreleased changes.

## [0.1.5] - 2026-12-11

### Changed

- Use native Popo Python boundaries for the standalone release-history helper and cover both YAML
  workflow/action suffixes consistently in automation, safety, headers and provenance policy.
- Align maintained Markdown navigation, ownership, community guidance and release structure with
  Popo; reuse shared Engineering procedures and reference conventions while preserving
  source-package contracts and historical evidence.  Replace duplicated Make guidance with links to
  owning guides.
- Consolidate release-history validation behind a shared project-neutral checker, retaining the dbt
  version adapter and standard-library-only PR gate.
- Expose Popo workflow linting through `make actionlint` without implicit tool installation.

## [0.1.4] - 2026-12-11

### Fixed

- Validate CD release tags against the configured release branch (`main` by default), independently
  of the default development branch, and report annotation or ancestry failures explicitly.

## [0.1.3] - 2026-12-11

### Fixed

- Synchronize `uv.lock` with the accepted `cyclonedx-bom==9.0.2` SBOM group, restoring locked setup
  in local development and GitHub Actions without relaxing `--locked`.
- Raise the canonical dbt-duckdb minimum to `>=1.11.1,<2`, matching the intended
  `dbt-duckdb==1.11.1` minimum fixture, with reviewed copied-file provenance.
- Align canonical project, dbt package and locked root versions at `0.1.3`; earlier `v0.1.1` and
  `v0.1.2` tags retained preparation metadata at `0.0.0`.

### Changed

- Include offline lock consistency in the repository Pre-Commit gate.
- Record the existing `v0.1.1` and `v0.1.2` tag scopes and their known metadata/lock limitations.
- Align documentation navigation, support guidance and roadmap readiness with Popo's structure;
  clarify shared/local ownership and link canonical procedures instead of duplicating checklists.
- Expand document-local Markdown reference links, reuse Popo reference labels where targets match,
  and sort footer definitions by exact destination and then label.

## [0.1.2] - 2026-12-11

- Updated the SBOM tool declaration to `cyclonedx-bom==9.0.2`.  The tagged lockfile still recorded
  7.2.2, so locked setup failed; v0.1.3 repairs the inconsistency.

## [0.1.1] - 2026-12-11

- Updated the minimum constraint fixture to dbt-duckdb 1.11.1 while canonical metadata retained
  `>=1.9,<2`.  Version 0.1.3 aligns the canonical minimum with 1.11.1 and records its provenance.

## [0.0.0] - 2026-12-11

### Added

- Initial reusable `travel_analytics` dbt package with `stg_weather`, `fct_weather_risk` and
  `mart_airport_day`, plus 13 SQL data contracts for grain, metrics, partitions and reconciliation.
- Synthetic DuckDB fixtures and a standalone harness covering two UTC dates, incremental replay,
  upstream deletions and corrected measurements; the demo produces 24 facts and six airport-day
  rows.
- Deterministic source archives with immutable Git commit pins, SHA-256 checksums and the MIT
  license.  Configurable checkout, repository identity, package paths and output names support other
  consumers.
- Disposable consumer installation tests, including exact prebuilt-artifact selection, and local, CI
  and manual cross-platform entry points.
- Locked Python 3.13 tooling, native pytest configuration, strict lint/type checks and explicit Make
  setup.  Reusable rules separate generic orchestration from project-selected commands.
- Native Popo guardrails for documentation, headers, workflow/action contracts, dependency minimums,
  Python policy, immutable action pins, repository safety and copied-file provenance.
- Shared optional hygiene hooks, editor/Git conventions and canonical Engineering procedures with
  locally owned source-package and consumer boundaries.
- Isolated minimum/newest runtime compatibility checks and Linux/macOS CI, with reusable setup,
  multiline dependency-cache inputs and environment diagnostics.
- Python script statement/branch coverage, including subprocess execution, through configurable
  terminal/JSON reporting without a coverage percentage threshold.
- Configurable isolated runtime SBOM generation and optional dependency auditing; audit failures
  retain findings and never apply automatic fixes.
- Annotated-tag source validation, exact artifact installation checks, runtime inventories and
  checksums, with separately gated optional GitHub publication.
- Project-neutral release-history and normalized metadata-identity validation, versioned release
  records, architecture/design guides, support guidance and operational recovery procedures.

### Changed

- Standardized the repository and checkout identity as `demo-dbt-travel`, formerly
  `demo-travel-dbt`, following `demo-<technology>-<domain>`.  The dbt package remains
  `travel_analytics`.
- Established runtime support as Python `>=3.13,<3.14`, DuckDB `>=2.0.1,<3` and dbt-duckdb
  `>=1.9,<2`; the lockfile selects the contributor environment.
- Aligned project URLs, license/notice metadata, file headers and shared tooling conventions with
  Popo while retaining source-checkout execution and dbt archives as the delivery contract.

[release notes archive]: docs/releases/README.md
