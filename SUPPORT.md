<!--
SUPPORT.md
demo-dbt-travel

Copyright © 2026 Dagitali LLC. All rights reserved.

Support channels, documented interfaces and maintenance expectations.

Responsibilities
- Direct users to canonical guides and sanitized reporting inputs.
- Keep support promises grounded in established project policy.

Maintainer Notes
- Keep behavior and documentation aligned with canonical project sources.
-->

# Support

- [Support Boundary](#support-boundary)
  - [Supported Surface](#supported-surface)
  - [Supported Versions](#supported-versions)
- [Where to Get Help](#where-to-get-help)
- [What to Include](#what-to-include)
- [Maintenance Expectations](#maintenance-expectations)

## Support Boundary

### Supported Surface

The documented source-checkout commands, exported dbt package and raw/model contracts form the
supported surface.  Python helpers implement checkout tooling; they are not an installed library
API.  Consumers own orchestration, credentials, warehouse profiles and operations.  Consult the
[configuration reference] for supported inputs and the [architecture] for ownership boundaries.

### Supported Versions

`pyproject.toml` declares runtime requirements and tool policy; `uv.lock` selects the contributor
environment.  The [release archive] records version-specific scope and validation.  Linux and macOS
CI are configured; verify actual hosted results before making platform claims.  Runtime
compatibility and maintenance of an older release are separate decisions; see
[maintenance expectations](#maintenance-expectations).

## Where to Get Help

- Start with the [README], [documentation index], [configuration reference] and [testing guide].
- Use the repository [issue tracker] for reproducible bugs, concrete requests or documentation fixes.
- Follow the [security policy] for sensitive reports.
- Follow the [Code of Conduct] for participation concerns.

Reports must omit credentials, private source, personal information, operational data and
confidential incident evidence.  Request an appropriate private channel for sensitive material.

## What to Include

Provide the version or full commit, operating system, Python/uv versions, exact command, expected
behavior, observed output and a minimal synthetic reproduction.  Include relevant configuration and
diagnostics after reviewing them for sensitive paths and values.  `make report-environment` captures
the selected interpreter and installed packages; the [testing guide] explains evidence boundaries.

Identify whether the failure occurs in a source checkout, staged commit, exported artifact or
consumer installation.  For hook failures, include the relevant staged/unstaged differences.  For
artifact failures, identify the source revision and pin checksum.  Consumers should include their
own installation or migration result rather than infer it from this repository's tests.

## Maintenance Expectations

This project is pre-1.0.  Review compatibility changes before updating a consumer pin.  No response
deadline, backport period or stable support window is promised.  Consumer deployment, credential
management, warehouse operations and consumer CI remain consumer responsibilities.

The [release policy] owns release classification, validation and recovery.  The [workflow map]
describes configured automation; those declarations do not establish successful hosted execution,
publication or repository protections.

[architecture]: ARCHITECTURE.md
[workflow map]: CI-CD-WORKFLOWS.md
[Code of Conduct]: CODE_OF_CONDUCT.md
[release policy]: CONTRIBUTING.md#release-policy
[README]: README.md
[security policy]: SECURITY.md
[configuration reference]: docs/CONFIGURATION.md
[documentation index]: docs/README.md
[testing guide]: docs/TESTING.md
[release archive]: docs/releases/README.md
[issue tracker]: https://github.com/Dagitali/demo-dbt-travel/issues
