<!--
CI-CD-WORKFLOWS.md
demo-travel-dbt

Copyright © 2026 Dagitali LLC. All rights reserved.

CI-CD-WORKFLOWS guidance and repository responsibilities.

Responsibilities
- CI-CD-WORKFLOWS guidance and repository responsibilities.

Maintainer Notes
- Keep behavior and documentation aligned with canonical project sources.
-->

# CI/CD Workflows

- [Workflow Map](#workflow-map)
- [Shared Setup and Quality Gates](#shared-setup-and-quality-gates)
- [Tagged Source Delivery](#tagged-source-delivery)
- [Optional Publication](#optional-publication)
- [Dependency Audit](#dependency-audit)
- [Local Validation and Recovery](#local-validation-and-recovery)

Local Make commands and hosted jobs use the same locked source-checkout setup.  Workflow
declarations describe intended execution; passing local checks do not establish hosted job results
or configured repository protections.

## Workflow Map

| Workflow | Trigger | Work | Permissions |
| --- | --- | --- | --- |
| [CI](.github/workflows/ci.yml) | PR, main/develop push, merge group, manual | Locked setup, quality gate and synthetic demo on Linux and macOS with Python 3.13 | Contents read |
| [CD](.github/workflows/cd.yml) | Version tag push or manual existing tag | Validate annotated tag and source, export bundle, upload artifacts; optionally publish | Build: contents read; publication: contents write |
| [Security](.github/workflows/security.yml) | Manual | Audit locked runtime requirements and retain findings | Contents read |

## Shared Setup and Quality Gates

The [setup action](.github/actions/setup-python-project/action.yml) installs the pinned uv version,
selects Python and runs `make install`.  CI runs `make check demo`.  `make check` includes offline
lock consistency, Ruff lint and formatting, mypy, Popo guardrails and pytest.  Setup can use the
network; tests use synthetic fixtures and local Git data without live services.  No CI job requires
cloud credentials.

Remote actions use full commit pins and jobs have bounded timeouts.  Ordinary checks never install
tools.  CI cancels superseded runs; CD preserves in-progress release validation.
[Dependabot](.github/dependabot.yml) routes routine dependency updates to `develop`; security
updates follow GitHub's default-branch behavior.  These declarations neither configure branch
protection nor create labels.

## Tagged Source Delivery

CD accepts an existing annotated `vMAJOR.MINOR.PATCH` tag whose commit is reachable from the
repository's default branch.  It checks out that commit, runs
`make check-release demo RELEASE_VERSION=TAG`, then exports that same commit.  Release checks align
project, dbt and locked versions and require a dated changelog entry, versioned release record and
archive link.

The uploaded `release-artifacts` artifact contains `travel-analytics.tar.gz`, `dbt-package.json` and
`SHA256SUMS`, retained for 14 days.  A tag push validates and uploads artifacts without creating a
GitHub Release.  The workflow does not build Python distributions or publish to a package registry.

## Optional Publication

Publication requires a manual dispatch from the default branch with `publish` selected,
`ENABLE_RELEASE_PUBLISHING` exactly `true`, and the `release` environment.  Before enabling it,
maintainers must separately authorize publication and configure and verify the environment's
reviewers and branch restrictions.  Those hosted settings are not created by workflow YAML.

The publication job downloads validated artifacts, checks their checksums and rechecks the remote
tag object before creating a release.  It runs no tagged project code, does not replace an existing
release and does not mark it latest.  GitHub generates notes using
[release-note categories](.github/release.yml); reconcile those notes with the reviewed version
record.  No publication or hosted configuration change is authorized by documenting this mechanism.

## Dependency Audit

The manual security workflow exports locked runtime requirements, installs the locked auditor in a
separate environment and queries advisory services.  It sends dependency names and versions to those
services, requires no cloud credentials, retains JSON findings even on failure and does not suppress
a failing result or apply fixes.  This is separate from offline source checks and is not a source
security review or an SBOM attestation.

## Local Validation and Recovery

Run `make install check demo` and, for a release,
`make check-release RELEASE_VERSION=vMAJOR.MINOR.PATCH`.  `actionlint` validates workflow syntax
when installed separately.  The [testing guide](docs/TESTING.md) describes artifact evidence.
Preserve tags; restore a prior reviewed consumer bundle and matching pin for rollback.  See the
[release policy](CONTRIBUTING.md#release-policy).
