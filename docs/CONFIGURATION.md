<!--
CONFIGURATION.md
demo-dbt-travel/docs

Copyright © 2026 Dagitali LLC. All rights reserved.

Runtime, contributor tooling and consumer configuration reference.

Responsibilities
- Identify canonical settings and explicit command overrides.
- Document warehouse, partition, source and delivery inputs.

Maintainer Notes
- Keep behavior and documentation aligned with canonical project sources.
-->

# Configuration Reference

- [Runtime and Environment](#runtime-and-environment)
- [Contributor Command Overrides](#contributor-command-overrides)
- [Source Export Configuration](#source-export-configuration)
- [Repository Policy](#repository-policy)
- [Output and Explanation](#output-and-explanation)
- [Warehouse and Partition](#warehouse-and-partition)
- [Raw and Output Contract](#raw-and-output-contract)
- [Consumer Pins and Releases](#consumer-pins-and-releases)

## Runtime and Environment

Python `>=3.13,<3.14`, DuckDB `>=2.0.1,<3` and dbt-duckdb `>=1.11.1,<2` are declared in
`pyproject.toml`.  Install the locked contributor environment with `make install`.  `make show-venv`
reports interpreter selection; active environments take priority for checks, otherwise Make selects
`.venv`.  Setup is explicit and does not replace an incompatible environment.  `make hooks`
separately installs optional hooks.

## Contributor Command Overrides

Project navigation URLs and license/notice metadata are declared under `[project]` in
`pyproject.toml`, following Popo's metadata structure.  `tool.uv.package = false` still preserves
source-checkout execution; these fields do not introduce a Python distribution or publication step.
License metadata does not change the explicit source-export include list or existing bundle bytes.

Pytest uses native `[tool.pytest]` settings, with `pytest>=9.1.1,<10` in the development group and a
configuration minimum of 9.1.  Discovery remains `qa/`, excluding `e2e` unless explicitly selected;
strict configuration/markers and importlib mode remain enabled.  Shared tool defaults do not change
dbt SQL discovery or the separate source-installation contract.

The root Makefile selects commands before loading reusable rules.  Override only the boundary needed
for a local environment or another source-package consumer.

| Variable | Default Role |
| --- | --- |
| `UV`, `PY`, `PYTHON` | Lockfile tool, bootstrap interpreter and check interpreter |
| `MYPY`, `PYTEST`, `TEST_ARGS` | Type checker, test runner and optional test arguments |
| `COVERAGE_DATA_FILE`, `COVERAGE_OUTPUT` | Generated coverage data and JSON report paths |
| `COVERAGE_COMMAND` | Explicit source scope, reporter and test selection for `test-coverage` |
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
| `ACTIONLINT_COMMAND` | Native Popo wrapper for explicitly installed workflow linting |
| `CHECK_TARGETS`, `CHECK_RELEASE_TARGETS` | Contributor and release check composition |
| `SOURCE_REVISION`, `SOURCE_DIST_DIR` | Explicit immutable export commit and output directory |
| `SOURCE_ROOT`, `SOURCE_REPOSITORY` | Source checkout and repository identity recorded in the pin |
| `SOURCE_PREFIX`, `SOURCE_ARCHIVE_NAME`, `SOURCE_PIN_NAME` | Package directory and output basenames |
| `SOURCE_PATHS` | Explicit root-relative paths supplied to the exporter |
| `DIST_BUILD_COMMAND` | Project-specific source exporter behind `make dist` |
| `RELEASE_CHANGELOG_COMMAND`, `RELEASE_RECORDS_COMMAND` | Dated-entry and historical-record validation |

For example, `make test TEST_ARGS="-k release"` selects release tests, and `make dist
SOURCE_REVISION=FULL_COMMIT SOURCE_DIST_DIR=/absolute/output` exports reviewed source. `make build`
uses the same `dist` target.  Checks never install tools; `dist` never deletes existing output or
publishes artifacts.  The metadata checker also accepts `--root` for validation of another source
checkout.

## Source Export Configuration

The root Makefile selects the exporter inputs; `.make/source.mk` dispatches `DIST_BUILD_COMMAND`.
These defaults retain the existing dbt consumer contract:

| Make Variable | CLI Option | Default |
| --- | --- | --- |
| `SOURCE_ROOT` | `--root` | Current checkout (`.` in Make; script checkout for direct CLI use) |
| `SOURCE_REPOSITORY` | `--repository` | `https://github.com/Dagitali/demo-dbt-travel` |
| `SOURCE_PREFIX` | `--prefix` | `travel_analytics` |
| `SOURCE_ARCHIVE_NAME` | `--archive-name` | `travel-analytics.tar.gz` |
| `SOURCE_PIN_NAME` | `--pin-name` | `dbt-package.json` |
| `SOURCE_PATHS` | `--paths` | `LICENSE dbt_project.yml models tests` |

For example, a source-package consumer can select another local checkout without editing the
exporter:

```sh
make dist SOURCE_ROOT=/path/to/source SOURCE_REVISION=FULL_COMMIT SOURCE_DIST_DIR=/path/to/artifacts \
  SOURCE_REPOSITORY=https://example.invalid/source SOURCE_PREFIX=example_package \
  SOURCE_ARCHIVE_NAME=example-source.tar.gz SOURCE_PIN_NAME=source-pin.json \
  SOURCE_PATHS='LICENSE dbt_project.yml models tests'
```

Direct CLI callers supply individual paths after `--paths`; Make treats `SOURCE_PATHS` as shell
arguments.  Select literal root-relative paths, without parent traversal or Git pathspec magic.  The
prefix and output names must each be a single safe path component, and the archive and pin names
must differ even on case-insensitive filesystems.  Configuration errors fail before creating output.
The repository value is caller-supplied identity, not verified ownership or a remote fetch target.

Exports still require a full immutable commit, read committed content only and preserve the pin's
`repository`, `revision` and `sha256` fields.  Existing checkout changes are excluded.  The standard
installation suite and CD use the default bundle layout; overriding inputs does not establish
compatibility for a different package.  Validate custom artifacts with their owning consumer.

## Repository Policy

`tool.popo.profiles.guardrails` selects native validators without duplicating their implementation.
`tool.popo.headers` supplies project/notice values and ordered root-relative rules for hash, HTML
and SQL comment headers.  Templates use `{filename}`, `{project}` and `{notice}`; directory-specific
rules precede broad file formats.  Each maintained source must match a rule or an explicit
preservation exception.  JSON, generated lock metadata, version selectors and licensing formats
retain their existing byte/consumer contracts.  Frontmatter instructions remain protected by
upstream checksums.

`tool.popo.automation` discovers workflow files, composite action metadata and auxiliary YAML.  Its
native checker verifies parsed references, local action targets and caller inputs.  Workflow and
action discovery, workflow safety and provenance coverage recognize both `.yml` and `.yaml`.  Shared
`*.y*ml` discovery globs cover either suffix without requiring files of both suffixes to exist.
These are globs, not regular expressions: `*` can match more than the optional `a`.  Header rules
use explicit `.yml`/`.yaml` pairs for precise classification and preserve each file's configured
directory identity.

The same profile checks immutable remote pins and copied-file provenance.  These checks inspect
configuration without running workflow shell code, installing tools, staging files or refreshing
hashes.

`tool.popo.python-boundaries` uses Popo's native AST inspection to keep the release-history helper
within an explicit standard-library import allowlist.  Third-party or dbt adapter dependencies fail
without executing imports.  Review the allowlist when adding dependencies, including another
standard library module.  Keep the separate site-packages-disabled CLI test: static import
inspection does not resolve dynamic imports or establish runtime isolation.

`tool.popo.dependencies` checks that `requirements/lowest.txt` pins the direct runtime lower bounds
from canonical metadata.  The fixture mirrors the declared spelling, such as `duckdb==2.0.1`.  It is
a constraint, not a second runtime requirements source and not the ordinary contributor lockfile.

Run `make dependency-policy file-headers automation-contracts` for focused validation.  A pass
establishes declared structure and interface consistency; verify actual local execution and hosted
behavior separately.  The [shared Engineering guide] links planning and operational procedures;
local configuration and commands remain authoritative here.

## Output and Explanation

After explicit `make install`, inspect the selected native policy from the checkout:

```console
uv run --no-sync python -m popo explain --profile guardrails
uv run --no-sync python -m popo check-all --profile guardrails --format json
```

`explain` reports check selection without running the checks. Native JSON output reports check
identifiers, diagnostics and pass/fail results. These commands inspect existing source and policy;
they do not install tools, repair files or establish hosted enforcement. The [testing guide] owns
command selection and evidence limits.

The Make interface also runs local release-history and dbt metadata checks. The configured native
profile does not implicitly replace them. Keep native validation separate from these source-package
contracts and from report generation or advisory queries.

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
The checker compares Python project names using standard normalization: case differences and runs of
`.`, `_` or `-` are equivalent.  Exactly one lock entry must match that identity.  Missing roots,
duplicate equivalent roots and version drift fail validation.  Metadata files retain their original
spelling; dbt identifiers and archive/pin names retain their explicit values.  See the
[name normalization specification].  See [release policy] for delivery safeguards.

[release policy]: ../CONTRIBUTING.md#release-policy
[testing guide]: TESTING.md
[shared Engineering guide]: engineering.md
[name normalization specification]: https://packaging.python.org/en/latest/specifications/name-normalization/
