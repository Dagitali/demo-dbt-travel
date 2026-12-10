<!--
CONFIGURATION.md
demo-travel-dbt/docs

Copyright © 2026 Dagitali LLC. All rights reserved.

Runtime, contributor tooling and consumer configuration reference.

Responsibilities
- Identify canonical settings and explicit command overrides.
- Document warehouse, partition, source and delivery inputs.

Maintainer Notes
- Keep behavior and documentation aligned with canonical project sources.
-->

# Configuration

- [Runtime and Environment](#runtime-and-environment)
- [Contributor Command Overrides](#contributor-command-overrides)
- [Repository Policy](#repository-policy)
- [Warehouse and Partition](#warehouse-and-partition)
- [Raw and Output Contract](#raw-and-output-contract)
- [Consumer Pins and Releases](#consumer-pins-and-releases)

## Runtime and Environment

Python `>=3.13,<3.14`, DuckDB `>=2.0.1,<3` and dbt-duckdb `>=1.9,<2` are declared in
`pyproject.toml`.  Install the locked contributor environment with `make install`.  `make show-venv`
reports interpreter selection; active environments take priority for checks, otherwise Make selects
`.venv`.  Setup is explicit and does not replace an incompatible environment.  `make hooks`
separately installs optional hooks.

## Contributor Command Overrides

The root Makefile selects commands before loading reusable rules.  Override only the boundary needed
for a local environment or another source-package consumer.

| Variable | Default Role |
| --- | --- |
| `UV`, `PY`, `PYTHON` | Lockfile tool, bootstrap interpreter and check interpreter |
| `MYPY`, `PYTEST`, `TEST_ARGS` | Type checker, test runner and optional test arguments |
| `ENVIRONMENT_REPORT_COMMAND` | Read-only installed-package report for the selected interpreter |
| `ARTIFACT_DIR`, `INSTALLATION_TEST_PATH`, `INSTALLATION_TEST_ARGS` | Existing source artifacts and opt-in consumer tests |
| `RUNTIME_ENV_DIR`, `SBOM_ENV_DIR`, `SBOM_OUTPUT` | Isolated inventory environments and generated report |
| `AUDIT_ENV_DIR`, `AUDIT_PYTHON` | Isolated auditor environment and interpreter |
| `AUDIT_REQUIREMENTS`, `AUDIT_FILENAME` | Exported runtime requirements and JSON findings |
| `AUDIT_EXPORT_COMMAND`, `AUDIT_SETUP_COMMAND`, `AUDIT_RUN_COMMAND` | Explicit audit preparation and separately invoked advisory command |
| `DEPENDENCY_BOUNDARY`, `DEPENDENCY_ENV_DIR`, `DEPENDENCY_PYTHON` | Selected compatibility resolution and isolated interpreter |
| `DEPENDENCY_INPUTS`, `DEPENDENCY_LOWEST_COMMAND`, `DEPENDENCY_NEWEST_COMMAND` | Canonical installer inputs and boundary setup commands |
| `DEPENDENCY_VERIFY_COMMAND`, `DEPENDENCY_REPORT_COMMAND`, `DEPENDENCY_CHECK_TARGETS` | Read-only compatibility verification and test composition |
| `DEMO_COMMAND` | Project-specific fixture verification |
| `LOCK_CHECK_COMMAND` | Read-only dependency-lock validation |
| `CHECK_TARGETS`, `CHECK_RELEASE_TARGETS` | Contributor and release check composition |
| `SOURCE_REVISION`, `SOURCE_DIST_DIR` | Explicit immutable export commit and output directory |
| `DIST_BUILD_COMMAND` | Project-specific source exporter behind `make dist` |
| `RELEASE_CHANGELOG_COMMAND`, `RELEASE_RECORDS_COMMAND` | Dated-entry and historical-record validation |

For example, `make test TEST_ARGS="-k release"` selects release tests, and `make dist
SOURCE_REVISION=FULL_COMMIT SOURCE_DIST_DIR=/absolute/output` exports reviewed source. `make build`
uses the same `dist` target.  Checks never install tools; `dist` never deletes existing output or
publishes artifacts.  The metadata checker also accepts `--root` for validation of another source
checkout.

## Repository Policy

`tool.popo.profiles.guardrails` selects native validators without duplicating their implementation.
`tool.popo.headers` supplies project/notice values and ordered root-relative rules for hash, HTML
and SQL comment headers.  Templates use `{filename}`, `{project}` and `{notice}`; directory-specific
rules precede broad file formats.  Each maintained source must match a rule or an explicit
preservation exception.  JSON, generated lock metadata, version selectors and licensing formats
retain their existing byte/consumer contracts.  Frontmatter instructions remain protected by
upstream checksums.

`tool.popo.automation` discovers workflow files, composite action metadata and auxiliary YAML.  Its
native checker verifies parsed references, local action targets and caller inputs.  The same profile
also checks immutable remote pins and copied-file provenance.  These checks inspect configuration
and never run workflow shell code, install tools, stage files or refresh hashes.

`tool.popo.dependencies` checks that `requirements/lowest.txt` pins the direct runtime lower bounds
from canonical metadata.  The fixture mirrors the declared spelling, such as `duckdb==2.0.1`.  It is
a constraint, not a second runtime requirements source and not the ordinary contributor lockfile.

Run `make dependency-policy file-headers automation-contracts` for focused validation.  A pass
establishes declared structure and interface consistency; verify actual local execution and hosted
behavior separately.  The [shared Engineering guide](engineering.md) links planning and operational
procedures; local configuration and commands remain authoritative here.

## Warehouse and Partition

`TRAVEL_WAREHOUSE` selects the standalone DuckDB path.  Prefer an absolute path; the harness default
is `data/travel.duckdb` in this checkout.  The harness replaces the synthetic raw relation and must
use a dedicated demo warehouse.  It disables dbt anonymous usage reporting during its dbt
subprocess.

The checked-in profile uses the configured warehouse and `analytics` schema.  Consumers provide
their own profiles; they are excluded from exports.  The `partition_date` dbt variable selects
incremental replacement.  The standalone harness builds `2026-11-29` over fixtures for `2026-11-28`
and `2026-11-29`.

## Raw and Output Contract

`raw.weather` supplies `observation_id`, `station`, `observed_at`, `observation_date`, `wind_kmh`,
`visibility_m`, `source_mode` and `loaded_at`.  Observation timestamps are interpreted in UTC.  Null
measurements remain visible and produce explicit unknown or incomplete indicators.

Models are `stg_weather`, `fct_weather_risk` and `mart_airport_day`.  Wind at least 40 km/h or
visibility below 1600 m triggers elevated screening; these thresholds are descriptive proxies, not
aviation operating minima or predictions of delays.  Airport-day aggregates retain observation
counts and exposure percentages.

## Consumer Pins and Releases

The exporter takes `--revision` as a full immutable commit and `--output` as an explicit directory.
`dbt-package.json` records repository, revision and SHA-256.  Verify both identity and bytes before
installing the local dbt package.  The project and dbt versions match the canonical version in
`pyproject.toml`; `make release-metadata RELEASE_VERSION=vMAJOR.MINOR.PATCH` checks the alignment.
See [release policy](../CONTRIBUTING.md#release-policy) for delivery safeguards.
