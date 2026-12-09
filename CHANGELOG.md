# Changelog

Versioned changes are summarized here; the [release archive](docs/releases/README.md)
contains compatibility, validation and recovery details.

- [Unreleased](#unreleased)
- [\[0.0.0\] - 2026-12-09](#000---2026-12-09)
  - [Added](#added)

## Unreleased

## [0.0.0] - 2026-12-09

### Added

- Initial reusable `travel_analytics` dbt package with `stg_weather`,
  `fct_weather_risk` and `mart_airport_day` models and SQL contract tests.
- Synthetic DuckDB fixture harness covering two UTC dates, incremental replay,
  partition replacement, upstream deletions and corrected measurements.
- Deterministic consumer source archives with immutable Git commit pins,
  SHA-256 checksums and the MIT license.
- Locked Python 3.13 tooling, explicit Make setup, read-only quality gates,
  Popo repository checks and standalone CI validation.
- Release notes archive and explicit release-record validation targets.
