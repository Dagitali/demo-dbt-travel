<!--
CI-CD-WORKFLOWS.md
demo-dbt-travel

Copyright © 2026 Dagitali LLC. All rights reserved.

Hosted workflow behavior, permissions and evidence boundaries.

Responsibilities
- Map triggers to shared setup, validation and delivery commands.
- Explain optional routing, auditing and publication configuration.

Maintainer Notes
- Keep behavior and documentation aligned with canonical project sources.
-->

# CI/CD Workflows

- [Workflow Map](#workflow-map)
- [Shared Setup and Quality Gates](#shared-setup-and-quality-gates)
- [Dependency Compatibility](#dependency-compatibility)
- [Pull Request Policy](#pull-request-policy)
- [Tagged Source Delivery](#tagged-source-delivery)
- [Optional Publication](#optional-publication)
- [Dependency Audit](#dependency-audit)
- [Runtime Inventory](#runtime-inventory)
- [Disposable Installation](#disposable-installation)
- [Local Validation and Recovery](#local-validation-and-recovery)

Local Make commands and hosted jobs use the same locked source-checkout setup.  Workflow
declarations describe intended execution; passing local checks do not establish hosted job results
or configured repository protections.

## Workflow Map

| Workflow | Trigger | Work | Permissions |
| --- | --- | --- | --- |
| [PR Gates] | PR and merge group | Optional target-branch rules and release-history validation | Routing: none; records: contents read |
| [CI] | PR, main/develop push, merge group, manual | Locked setup, quality gate and synthetic demo on Linux and macOS with Python 3.13 | Contents read |
| [CD] | Version tag push or manual existing tag | Validate annotated tag and source, export bundle, upload artifacts; optionally publish | Build: contents read; publication: contents write |
| [SBOM] | Main-branch dependency/tooling changes or manual | Inventory the locked runtime in an isolated environment | Contents read |
| [Installation] | Manual | Install and build an exported local package on Linux and macOS | Contents read |
| [Security] | Manual | Audit locked runtime requirements and retain findings | Contents read |

## Shared Setup and Quality Gates

The [setup action][Python setup action] installs the pinned uv version, resolves Python from
`.python-version` unless the caller overrides it, and runs `make install` by default.  Its inputs
also select a different version file, uv version, project directory, dependency cache paths or Make
setup target.  `cache-dependency-path` accepts newline-separated paths or globs; every entry is
relative to `working-directory`.  Blank lines are ignored and an empty list is rejected before tool
setup.  `install: 'false'` skips project installation; PR record checks and auditing use this mode.
No shared action assumes a fixed Python version or a `.venv/bin/python` path.  CI runs
`make check demo` and `make test-installation`.  `make check` includes offline lock consistency,
Ruff lint and formatting, mypy, Popo guardrails and pytest.  The shared profile now includes native
file-header and automation-contract checks, covering local action interfaces as well as workflow
sources.  Setup can use the network; tests use synthetic fixtures and local Git data without live
services.  No CI job requires cloud credentials.

After installation, shared setup runs `make report-environment` to report the selected Python
version and installed packages, complementing uv/version and path diagnostics.  `install: 'false'`
skips that installed-environment report so setup-only callers do not require a contributor
environment.  The root selects a uv package listing; reusable Make rules also support pip or another
caller-selected reporting command.  Reporting never installs tools or changes the lockfile.

Remote actions use full commit pins and jobs have bounded timeouts.  Ordinary checks never install
tools.  CI run names identify PR source/target branches, merge queues, pushes or manual dispatches
using Popo's shared event context.  Job identifiers remain stable.  CI cancels superseded runs; CD
preserves in-progress release validation.  [Dependabot] routes routine
dependency updates to `develop`; security updates follow GitHub's default-branch behavior.  These
declarations neither configure branch protection nor create labels.

Each locked platform job also runs `make test-coverage` separately from the ordinary quality gate.
It reports Python script statement/branch coverage and generates JSON in the runner workspace,
without a percentage threshold or artifact upload.  Collection includes child interpreters but does
not measure dbt SQL coverage.  See the [coverage guide]
for configurable outputs and evidence limits.

## Dependency Compatibility

CI also resolves the declared minimum and newest compatible runtime selections in separate Ubuntu
jobs.  Shared setup uses the canonical Python version file and `install: 'false'`; its dependency
cache includes both canonical metadata and the minimum constraints fixture.  `make dependency-setup`
explicitly prepares the selected environment.  `make test-dependencies` checks installed
requirements, reports resolved versions and runs the normal regression and disposable consumer
installation suites with that environment's interpreter.

For local minimum-version validation, run these commands; repeat with `newest` for the other
selection:

```sh
make dependency-setup DEPENDENCY_BOUNDARY=lowest
make test-dependencies DEPENDENCY_BOUNDARY=lowest
```

The default directories are `build/dependencies-lowest` and `build/dependencies-newest`.  Setup
refuses to reuse the locked development or active environment.  It reads dependency declarations and
the development group from `pyproject.toml`; the lowest selection also applies
`requirements/lowest.txt` as a constraint.  Newest permits upgrades within declared ranges.  The
setup uses dependency installation rather than installing this source project as a wheel.  Neither
path updates `uv.lock`, and ordinary checks never install compatibility environments.

The minimum fixture covers direct runtime dependencies only.  Development tools and transitive
dependencies resolve compatibly within their declarations; this does not establish every transitive
minimum or every allowed combination.  Newest is the resolver's selection when setup runs, not a
permanent version promise.  Locked Linux/macOS validation remains separate.  The added jobs do not
configure hosted required-check rules; verify emitted names and enforcement through the
[shared required-check procedure].

## Pull Request Policy

The PR workflow follows Popo's configurable `PR_TARGET_RULES` interface: a JSON object keyed by
exact target branch.  Each rule supplies `head_pattern` and optional `same_repository`.  An unset
variable applies no additional hosted routing restriction.  The contributor policy still requires
reviewed feature PRs into `develop` and allows stacked PRs; configuring hosted enforcement is a
separate maintainer action.

The release-record job checks all dated changelog versions, valid calendar dates, duplicate
versions, matching document headings and archive links.  Display names are arbitrary; each record's
top-level heading must end with `vMAJOR.MINOR.PATCH`.  Release and hotfix branch names also select a
required candidate, including Popo's `release/prepare-VERSION` form.  The checker uses only the
Python standard library and needs no installed project dependencies.

## Tagged Source Delivery

CD accepts an existing annotated `vMAJOR.MINOR.PATCH` tag whose commit is reachable from the release
branch (`main` by default, configurable through the `RELEASE_BRANCH` repository variable).  This is
independent of the repository's default development branch.  It checks out that commit, runs `make
check demo docs-markdown release-changelog release-metadata
RELEASE_VERSION=TAG`, then exports that same commit through `make dist
SOURCE_REVISION=COMMIT`. `SOURCE_DIST_DIR` selects the output location.  Release checks align
project, dbt and locked versions and require a dated changelog entry, versioned release record and
archive link.  CD then runs `make test-installation ARTIFACT_DIR=DIR` against that exact export
before uploading it; a missing or invalid supplied bundle is never rebuilt.

The `RELEASE_ARTIFACT_NAME` and `ARTIFACT_RETENTION_DAYS` workflow settings select the artifact name
and retention.  With the default settings, the uploaded `release-artifacts` artifact contains
`travel-analytics.tar.gz`, `dbt-package.json`, `python-sbom.json` and `SHA256SUMS`, retained for 14
days.  A tag push validates and uploads artifacts without creating a GitHub Release.  The workflow
does not build Python distributions or publish to a package registry.

## Optional Publication

Publication requires a manual dispatch from the default branch with `publish` selected,
`ENABLE_RELEASE_PUBLISHING` exactly `true`, and the `release` environment.  Before enabling it,
maintainers must separately authorize publication and configure and verify the environment's
reviewers and branch restrictions.  Those hosted settings are not created by workflow YAML.

The publication job downloads validated artifacts, checks their checksums and rechecks the remote
tag object before creating a release.  It runs no tagged project code, does not replace an existing
release and does not mark it latest.  GitHub generates notes using
[release-note categories]; reconcile those notes with the reviewed version
record.  No publication or hosted configuration change is authorized by documenting this mechanism.

## Dependency Audit

The manual security workflow exports locked runtime requirements, installs the locked auditor in a
separate environment and queries advisory services.  It sends dependency names and versions to those
services, requires no cloud credentials, retains JSON findings even on failure and does not suppress
a failing result or apply fixes.  This is separate from offline source checks and is not a source
security review or an SBOM attestation.

The same explicit local interface is available through `make audit-setup`, followed by `make audit`.
Setup exports runtime requirements to `build/audit/runtime-requirements.txt` and installs only the
locked `audit` group in `build/audit-tools`.  It excludes development/default groups and this source
project from the runtime export.  The tool environment must be distinct from the contributor and
active environments and pass the shared Python reuse checks.  `make audit` requires the prepared
requirements and tools; it never installs packages, refreshes the export or applies fixes.  Advisory
queries need network access even after setup.

The root Makefile selects export, installation and audit commands; `.make/audit.mk` dispatches those
commands without assuming a package name or installer.  Paths and commands are caller overrides; the
[configuration reference] lists them.  Findings default to `reports/audit.json`.  A failed audit
preserves its report and failing exit status.  The manual workflow follows Popo's `AUDIT_FILENAME`,
`AUDIT_ARTIFACT_NAME` and `ARTIFACT_RETENTION_DAYS` settings, uploading findings when present even
if the audit failed.  Its default artifact is `runtime-dependency-audit`, retained for 14 days; it
does not publish a release.

## Runtime Inventory

The SBOM workflow follows Popo's isolated-runtime pattern through configurable Make commands.  `make
sbom-setup` explicitly prepares `build/runtime` with locked runtime dependencies and
`build/sbom-tools` with only the separately locked `sbom` tool group.  Existing environments must
pass the shared interpreter checks.  Runtime, generator, development and active environments must be
distinct; ordinary source checks do not install inventory tools.

`make sbom` generates `reports/python-sbom.json` and validates its CycloneDX schema.  Override
`RUNTIME_ENV_DIR`, `SBOM_ENV_DIR`, `SBOM_OUTPUT` or the root-selected setup/generation commands for
another project or output location.  The inventory includes installed runtime dependencies and
bootstrap tools.  It excludes development tools, the generator and this source project, which is not
installed as a Python distribution.  A runtime inventory is not a signature, source inventory,
vulnerability assessment or independently verified attestation.

The supplementary workflow runs on relevant `main` pushes and manual dispatch, uploading a 14-day
artifact.  CD also inventories the tagged checkout's locked runtime, adds the document to the source
deliverables and computes checksums after installation and inventory validation.  Its publication
job still downloads validated artifacts and executes no tagged project code.

## Disposable Installation

`make test-installation` exports committed `HEAD` into a temporary directory by default.  It
verifies Git identity and the pin checksum, extracts the package using the safe tar data filter, and
installs it with local `dbt deps` into an unrelated temporary consumer.  That consumer builds a
model through the package's public dbt references against synthetic raw data; it uses neither
registry dependencies nor the checkout's warehouse profile.

For delivery evidence, supply `ARTIFACT_DIR` to test already-built artifacts.  The pin must identify
the checked-out commit.  CI runs this suite on Linux and macOS; the manual installation workflow
provides the same disposable check.  It does not publish, use cloud credentials or replace the
orchestration demos' own migration suites.

## Local Validation and Recovery

Use the [shared incident response and required-check procedures][shared required-check procedure] to
coordinate diagnosis and separately authorized hosted changes.  Existing CI job names and triggers
are retained when extending the local guardrails profile.

Run `make install check demo` and, for a release,
`make check-release RELEASE_VERSION=vMAJOR.MINOR.PATCH`.  `make actionlint` delegates workflow
validation to Popo when `actionlint` is installed separately.  The [testing guide] describes
artifact evidence.  Preserve tags; restore a prior reviewed consumer bundle and matching pin for
rollback.  See the [release policy].

[Python setup action]: .github/actions/setup-python-project/action.yml
[Dependabot]: .github/dependabot.yml
[release-note categories]: .github/release.yml
[CD]: .github/workflows/cd.yml
[CI]: .github/workflows/ci.yml
[Installation]: .github/workflows/deployment-test.yml
[PR gates]: .github/workflows/pr.yml
[SBOM]: .github/workflows/sbom.yml
[Security]: .github/workflows/security.yml
[release policy]: CONTRIBUTING.md#release-policy
[configuration reference]: docs/CONFIGURATION.md#contributor-command-overrides
[testing guide]: docs/TESTING.md
[coverage guide]: docs/TESTING.md#python-coverage-reporting
[shared required-check procedure]: docs/engineering.md
