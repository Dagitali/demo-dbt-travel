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
- [\[0.0.0\] - 2026-12-11](#000---2026-12-11)
  - [Added](#added)
  - [Changed](#changed)

## Unreleased

- Align documentation navigation, support guidance and roadmap readiness with Popo's structure;
  clarify shared/local ownership and link canonical procedures instead of duplicating checklists.
- Expand document-local Markdown reference links, reuse Popo reference labels where targets match,
  and sort footer definitions by exact destination and then label.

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
