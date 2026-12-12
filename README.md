<!--
README.md
demo-dbt-travel

Copyright © 2026 Dagitali LLC. All rights reserved.

Project overview, contributor quick start and consumer entry points.

Responsibilities
- Introduce the supported source workflow and data contract.
- Link canonical guides rather than duplicating detailed policy.

Maintainer Notes
- Keep behavior and documentation aligned with canonical project sources.
-->

# Demo dbt Travel

Standalone DuckDB/dbt airport weather exposure analytics and a reusable source package.

All fixtures are synthetic; metrics describe weather exposure, not actual flight delays or corporate
travel costs.  The source package is a building block for demos of data engineering and data science
stacks, including how transformation, orchestration and analysis tools work together.

- [Getting Started](#getting-started)
- [At a Glance](#at-a-glance)
- [Release Status](#release-status)
- [Requirements](#requirements)
- [Quick Start](#quick-start)
- [Consumer Contract](#consumer-contract)
- [Package Installation](#package-installation)
- [Development](#development)
- [Configuration](#configuration)
- [Design Boundaries](#design-boundaries)
- [License](#license)
- [Contributing](#contributing)
- [Documentation](#documentation)
- [Reproducible Consumer Export](#reproducible-consumer-export)
- [Runtime Inventory](#runtime-inventory)

## Getting Started

- Check [Requirements](#requirements) and run the [Quick Start](#quick-start) for the synthetic demo.
- Review the [Consumer Contract](#consumer-contract) before supplying another data source.
- Use [Package Installation](#package-installation) and [Reproducible Consumer Export](#reproducible-consumer-export)
  to integrate the source package with an orchestration or analysis stack.
- Follow [Development](#development) and the [contributing guide] to change the project itself.
- Use the [documentation index] for configuration, testing and maintenance guidance.

## At a Glance

- Transform consumer-provided observations into staging, weather-exposure facts and airport-day aggregates.
- Exercise incremental replay, upstream corrections and deletions with synthetic offline fixtures.
- Export reviewed commits as deterministic source bundles with matching revision and checksum pins.
- Reuse Make and Popo interfaces across local checks, hooks and CI, with separate consumer installation tests.

## Release Status

Version **0.1.5** (2026-12-11) consolidates release validation, expands native guardrail coverage
and aligns maintained Markdown with Popo. The [release notes] and [release archive] record scope
and validation.

This project is pre-1.0. Review the [changelog] before updating a consumer pin and the [support guide]
for maintenance expectations. The [release policy] distinguishes prepared source, validated artifacts,
annotated tagging and optional GitHub publication; release documentation alone does not establish
hosted success or publication.

## Requirements

Use Python 3.13, uv and Make for checkout commands.  Runtime dependency ranges, including DuckDB and
dbt-duckdb, are declared in `pyproject.toml`; see the [configuration reference] for supported
versions and explicit environment selection.  No cloud account or live weather service is required
for the synthetic demo.

## Quick Start

The repository and checkout project use `demo-dbt-travel`; the reusable dbt package remains
`travel_analytics`.  Existing reviewed archives and commit pins retain their immutable identities.

Run `make install`, `make check`, then `make demo`.  Run `make test-installation` to verify an
exported package in a disposable consumer.  The fixture harness creates 24 raw observations for two
UTC dates; dbt produces 24 facts and six airport-day rows, with two elevated observations per
airport/day.  No live API is contacted.  Set `TRAVEL_WAREHOUSE` to an absolute path for a different
local database.

After installation, `make report-environment` reports the selected Python version and installed
packages for reproducible diagnostics.  `make show-venv` describes environment paths before setup.

Run `make test-coverage` separately for Python script branch coverage and a JSON report.  See the
[coverage guide] for scope, output paths and limitations.

## Consumer Contract

Consumers supply raw.weather with observation_id, station, observed_at, observation_date, wind_kmh,
visibility_m, source_mode and loaded_at.  Models retain stg_weather, fct_weather_risk and
mart_airport_day in the configured analytics schema.  Set partition_date for incremental builds.
Replacing a partition removes facts that disappeared upstream.  Null measurements remain explicit.

## Package Installation

Downstream orchestration projects consume a Git-commit-pinned, SHA-256-verified source archive
through a local dbt package installed during explicit setup.  This keeps private CI independent of
cross-repository credentials or adjacent clones.  Release bundles retain an immutable commit pin and
content checksum.  Regenerate from a reviewed release commit and update consumers together; never
edit installed package SQL.  Models and tests are owned here.  Profiles and orchestrator-specific
source/asset mappings belong to consumers.  Git package installation can replace the archive when
cross-repository authentication is separately configured.

## Development

Install the locked tooling with `make install` and run `make check` before review.  Optional hooks
and CI delegate to the same Make and Popo policy interfaces.  `make actionlint` validates workflows
when `actionlint` is installed explicitly.  The [contributing guide] owns setup, source style,
documentation synchronization and release policy; the [testing guide] owns test selection and
artifact evidence.

## Configuration

Native guardrails cover both YAML workflow/action suffixes and the reusable release-history helper's
import boundary.  The [configuration reference] owns the policy details.

`pyproject.toml` owns project identity, dependency ranges and native tool policy; `uv.lock` selects
the contributor environment.  The [configuration reference] documents runtime inputs, command
overrides and source-export options.  Runtime minimums are checked with `make dependency-policy`;
the [dependency compatibility guide] explains isolated minimum/newest validation.

Contributor automation accepts multiple dependency-cache inputs for nested source checkouts.  See
the [setup interface] and [staging guidance] for explicit setup and consistent commit snapshots.

## Design Boundaries

[Architecture] describes component ownership and data flow.  The [design comparison] records the
runtime, packaging and consumer choices that differ from Popo.  Reusable development and recovery
procedures live in the [shared Engineering guide][engineering guidance]; local guides own this
project's executable commands and data contracts.

## License

This project is licensed under the [MIT License].  Third-party attribution and notice information is
recorded in [NOTICE].

## Contributing

Bug reports, focused proposals, tests, documentation and implementation contributions are welcome.
Follow the [contributing guide] and [Code of Conduct].  Use the [support guide] for help and the
[security policy] for sensitive reports.

## Documentation

Use the [documentation index] for task-based navigation, owning guides and canonical sources.
The [agent instructions] map ownership and validation duties for automated contributions. The
[changelog] summarizes versioned changes; the [release archive] retains release-specific scope and
validation.  [Roadmap] records active readiness work.

## Reproducible Consumer Export

Release validation accepts equivalent Python project-name spellings in canonical metadata and the
lockfile, following Popo's normalization convention.  It requires a unique matching root and aligned
versions; see [release identity checks].

Run `make dist SOURCE_REVISION=COMMIT SOURCE_DIST_DIR=DIR` with a full reviewed commit hash and an
explicit output directory.  The direct CLI remains available as `scripts/export_package.py
--revision COMMIT --output DIR`.  Copy the resulting archive to the consumer dbt directory and its
pin JSON into config, then run `make dbt-deps` and the consumer gates.  The exporter does not fetch,
merge, tag or publish anything.  CI verifies deterministic bytes and Git identity.

Export tooling also accepts another checkout, repository identity, package prefix, output names and
an explicit path selection through root Make variables or CLI options.  Defaults preserve the
existing consumer bundle and pin format.  See the [source-export configuration] before overriding
them; custom bundles need their own consumer validation.

## Runtime Inventory

For optional vulnerability auditing, run `make audit-setup`, then `make audit` explicitly.  These
commands use isolated tools and public advisory services; see the [dependency audit guide] for
report paths and overrides.

Run `make sbom-setup` to prepare separate locked runtime and inventory-tool environments, then `make
sbom` to generate a validated CycloneDX report under `reports/`.  These explicit commands are
separate from offline source checks.  See the [workflow guide].

[agent instructions]: AGENTS.md
[Architecture]: ARCHITECTURE.md
[changelog]: CHANGELOG.md
[Workflow map]: CI-CD-WORKFLOWS.md
[dependency audit guide]: CI-CD-WORKFLOWS.md#dependency-audit
[dependency compatibility guide]: CI-CD-WORKFLOWS.md#dependency-compatibility
[workflow guide]: CI-CD-WORKFLOWS.md#runtime-inventory
[setup interface]: CI-CD-WORKFLOWS.md#shared-setup-and-quality-gates
[Code of Conduct]: CODE_OF_CONDUCT.md
[contributing guide]: CONTRIBUTING.md
[staging guidance]: CONTRIBUTING.md#make-and-upstream-configuration
[release policy]: CONTRIBUTING.md#release-policy
[design comparison]: DESIGN.md#intentional-differences-from-popo
[MIT License]: LICENSE
[NOTICE]: NOTICE
[Roadmap]: ROADMAP.md
[security policy]: SECURITY.md
[support guide]: SUPPORT.md
[configuration reference]: docs/CONFIGURATION.md
[release identity checks]: docs/CONFIGURATION.md#consumer-pins-and-releases
[source-export configuration]: docs/CONFIGURATION.md#source-export-configuration
[documentation index]: docs/README.md
[testing guide]: docs/TESTING.md
[coverage guide]: docs/TESTING.md#python-coverage-reporting
[engineering guidance]: docs/engineering.md
[release archive]: docs/releases/README.md
[release notes]: docs/releases/v0.1.5.md
