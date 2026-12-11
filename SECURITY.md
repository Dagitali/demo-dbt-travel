<!--
SECURITY.md
demo-dbt-travel

Copyright © 2026 Dagitali LLC. All rights reserved.

Sensitive reporting and dependency-audit support boundaries.

Responsibilities
- Keep private data and credentials out of public reports.
- Describe advisory checks without implying remediation or attestation.

Maintainer Notes
- Keep behavior and documentation aligned with canonical project sources.
-->

# Security

- [Supported Boundary](#supported-boundary)
- [Reporting Sensitive Issues](#reporting-sensitive-issues)
- [Dependency Checks](#dependency-checks)

## Supported Boundary

This educational local demo uses synthetic fixtures.  Do not submit credentials, personal travel
records or private warehouse data.  Runtime requirements live in `pyproject.toml`; no fixed security
backport period is promised.

## Reporting Sensitive Issues

Use an established private maintainer channel.  If a suitable contact is not known, request one
without posting exploit details or sensitive records.  Confirm an appropriate reporting contact
before any future public visibility change.

## Dependency Checks

The manual [security workflow] audits locked runtime requirements against advisory services and
retains findings without suppressing failure.  It is separate from offline tests and does not
establish source security, deployed-service security or remediation.  See the [workflow map] for
network and tool boundaries.

[security workflow]: .github/workflows/security.yml
[workflow map]: CI-CD-WORKFLOWS.md#dependency-audit
