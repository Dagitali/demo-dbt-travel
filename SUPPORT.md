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
- [Getting Help](#getting-help)
- [Maintenance Expectations](#maintenance-expectations)

## Support Boundary

The documented source-checkout commands, dbt models and raw-data contract form the supported
surface.  Runtime boundaries live in `pyproject.toml`; the lockfile selects the contributor
environment.  [Release records][release archive] describe version-specific scope and validation.
Linux and macOS CI are configured; local results do not establish hosted or Windows compatibility.

## Getting Help

Start with the [README], [configuration][configuration reference], [testing guide] and
[workflow map].  Use the repository's issue tracker for sanitized bug reports and concrete requests.
Include the version or commit, OS, Python and uv versions, exact command, expected behavior, actual
output and a minimal synthetic example.

Do not include credentials, personal travel records or private warehouse data.  Follow
[Security][security policy] for sensitive reports and the [Code of Conduct] for participation
concerns.

## Maintenance Expectations

This educational project is pre-1.0.  No response deadline, backport period or stable support window
is promised.  Consumer orchestration, credential management, warehouse operations and consumer CI
remain the consumer's responsibility.

[workflow map]: CI-CD-WORKFLOWS.md
[Code of Conduct]: CODE_OF_CONDUCT.md
[README]: README.md
[security policy]: SECURITY.md
[configuration reference]: docs/CONFIGURATION.md
[testing guide]: docs/TESTING.md
[release archive]: docs/releases/README.md
