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

# Security Policy

- [Reporting a Vulnerability](#reporting-a-vulnerability)
- [What to Include](#what-to-include)
- [Security Model](#security-model)
  - [Dependency Checks](#dependency-checks)
- [Consumer Responsibilities](#consumer-responsibilities)
- [Maintenance and Disclosure](#maintenance-and-disclosure)

<a id="reporting-sensitive-issues"></a>

## Reporting a Vulnerability

Keep exploit details, credentials, personal data, private source and confidential incident evidence
out of public issues and pull requests.  Coordinate privately with maintainers.  Use GitHub private
vulnerability reporting when enabled; otherwise request an appropriate private channel without
disclosing the finding.  This policy does not establish that a hosted reporting feature is enabled
or that a particular reporting address is monitored.

## What to Include

Provide the affected release or full revision, impact, minimal sanitized reproduction, execution
environment, relevant configuration and any mitigation.  Identify whether the finding affects source
validation, an exported bundle or a consumer installation.  Share sensitive evidence only through
the agreed private channel.

## Security Model

This source package runs local DuckDB/dbt transformations and uses synthetic fixtures for its demo
and tests. Ordinary repository checks are distinct from explicit setup, dependency installation,
source export and consumer execution. The [architecture] explains the execution and trust boundaries.

Workflow permissions and immutable action pins constrain specific interfaces; they do not establish
that dependencies, source inputs or consumer deployments are safe.  Read-only validation is not a
process or filesystem sandbox.  Run tools with permissions appropriate to the input and execution
environment.

### Dependency Checks

The manual [security workflow] audits locked runtime requirements against advisory services and
retains findings without suppressing failure.  It is separate from offline tests.  Runtime inventory
and advisory reports provide evidence rather than certification or remediation.  The [workflow map]
owns network, tool and report boundaries.

## Consumer Responsibilities

Consumers own source trust, execution isolation, dependency installation, profiles, credentials,
warehouse access, diagnostic disclosure and remediation.  Use sanitized fixtures in reports; do not
submit personal travel records or private warehouse data.  This repository's checks do not establish
security or migration compatibility for each consumer environment.

## Maintenance and Disclosure

Coordinate disclosure with maintainers and include the affected release and known mitigation.  No
response deadline, security backport period or supported-security-release matrix is promised.  The
[support guide] describes maintenance expectations; the [release policy] owns delivery and recovery
safeguards.

[security workflow]: .github/workflows/security.yml
[architecture]: ARCHITECTURE.md
[workflow map]: CI-CD-WORKFLOWS.md#dependency-audit
[release policy]: CONTRIBUTING.md#release-policy
[support guide]: SUPPORT.md
