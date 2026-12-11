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

Versioned changes are summarized here; the [release archive](docs/releases/README.md) contains
compatibility, validation and recovery details.

- [Unreleased](#unreleased)
  - [Changed](#changed)
  - [Added](#added)
- [\[0.0.0\] - 2026-12-09](#000---2026-12-09)
  - [Added](#added-1)

## Unreleased

### Changed

- Rename the repository and checkout project from `demo-travel-dbt` to `demo-dbt-travel` to follow
  `demo-<technology>-<domain>`.  Preserve the `travel_analytics` dbt package, model contracts, archive
  filenames and release version.

- Generalize release metadata identity matching with standard Python project-name normalization,
  following Popo's dependency policy.  Accept equivalent case/separator spellings while rejecting
  absent or ambiguous lock roots; preserve version checks and original metadata bytes.
- Align canonical project URLs, license/notice metadata and native pytest configuration with Popo.
  Raise the development pytest minimum to 9.1.1 while preserving default regression discovery,
  strict runner settings and opt-in source-installation tests.
- Align CI with Popo's branch-coverage reporting through a configurable, explicit Make target and
  locked pytest-cov tooling.  Measure checkout scripts including subprocess execution, generate
  terminal/JSON reports and retain ordinary checks without a coverage percentage threshold.
- Generalize source exports with caller-selected checkouts, repository identity, package prefixes,
  paths and artifact names through Make and CLI inputs.  Preserve default archive bytes, committed
  source selection and existing consumer pin fields.
- Align CI/CD, setup-action and hook header guidance with Popo, including permissions, publication,
  diagnostics and staged-snapshot boundaries; record intentional differences through reusable
  configuration and source-package contracts.
- Align nested Python string formatting with Popo and add a configurable read-only environment
  report shared by local diagnostics and setup automation; setup-only callers skip installed-package
  reporting.
- Align the development Ruff range with Popo (`>=0.16.9,<0.18`) so the declared minimum supports
  the shared nested-string formatting setting.
- Generalize optional dependency-audit preparation and execution through caller-configurable Make
  rules; align manual workflow artifact settings and audit documentation with Popo while retaining
  isolated locked tooling, explicit advisory queries and failing findings.
- Align shared hygiene hooks and CI event-context names with Popo.  Generalize setup caching to
  newline-separated dependency paths/globs and include minimum constraints in compatibility cache
  inputs; document consistent partial staging for copied files and policy configuration.
- Raise the DuckDB runtime minimum from 1.4 to 2.0.1, the latest stable release, and align the
  minimum-dependency fixture and lock metadata.  Older DuckDB versions are no longer supported.

### Added

- Mirror canonical direct runtime minimums in a checked constraints fixture using Popo's native
  dependency policy, and test minimum/newest compatible selections in isolated CI environments.
- Expose compatibility setup and read-only verification through reusable Make rules while preserving
  the locked development environment and source-checkout execution contract.
- Enforce maintained-file header structure and local action interfaces with native Popo validators
  selected through repository configuration and reusable Make entry points.
- Link canonical Engineering development, release, incident and required-check procedures while
  retaining project-specific commands and contracts locally.
- Validate source bundles in disposable dbt consumers, including exact prebuilt-artifact selection
  in CD, opt-in local tests and a manual cross-platform installation workflow.
- Add configurable isolated runtime inventories with a separately locked CycloneDX tool group,
  supplementary SBOM workflow and validated release inventory artifacts.
- Add configurable PR routing and project-neutral validation of dated release history, matching
  version headings and archive links using a standard-library checker.
- Generalize shared setup with caller overrides and optional installation; expose source export,
  test and release commands through reusable Make interfaces.
- Adopt Popo's general editor, ignore and diagram guidance, and replace placeholder file-header
  responsibilities with concrete maintenance contracts.
- Align contributor documentation, file headers, editor/Git defaults, optional hooks and dependency
  review with Popo; record adopted configuration provenance.
- Add a shared locked setup action, Linux/macOS CI, annotated-tag source delivery, separately gated
  GitHub publication and manual isolated runtime auditing.
- Validate release metadata and archive records with offline regression coverage.


## [0.0.0] - 2026-12-09

### Added

- Initial reusable `travel_analytics` dbt package with `stg_weather`, `fct_weather_risk` and
  `mart_airport_day` models and SQL contract tests.
- Synthetic DuckDB fixture harness covering two UTC dates, incremental replay, partition
  replacement, upstream deletions and corrected measurements.
- Deterministic consumer source archives with immutable Git commit pins, SHA-256 checksums and the
  MIT license.
- Locked Python 3.13 tooling, explicit Make setup, read-only quality gates, Popo repository checks
  and standalone CI validation.
- Release notes archive and explicit release-record validation targets.
