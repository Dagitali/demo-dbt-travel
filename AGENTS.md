<!--
AGENTS.md
demo-dbt-travel

Copyright © 2026 Dagitali LLC. All rights reserved.

Repository boundaries, collaboration and agent validation duties.

Responsibilities
- Preserve user work and keep changes within the authorized scope.
- Require source-backed validation and reviewed integration.

Maintainer Notes
- Preserve user work and execute the authorized scope with reviewable results.
-->

# Agent Instructions

These instructions apply to automated agents working in this repository. User and system
instructions take precedence. Use the [agent workflow] and [task templates] to scope work; the
local guides own this project's commands, contracts and validation requirements.

- [Repository Boundaries](#repository-boundaries)
- [Agent Operating Model](#agent-operating-model)
- [Repository Map](#repository-map)
- [Development Policy](#development-policy)
- [Documentation Obligations](#documentation-obligations)
- [Validation Commands](#validation-commands)
- [Git and Automation](#git-and-automation)
- [Release Readiness](#release-readiness)
- [Validation and Completion](#validation-and-completion)
- [Completion Report](#completion-report)

## Repository Boundaries

Treat `pyproject.toml` as canonical for project identity, runtime requirements and tool policy.
Preserve the source-checkout execution contract and dbt source-package layout. Consumers own
orchestration, credentials and warehouse profiles. Preserve model names and data contracts across
downstream consumers; validate their migration suites before changing those contracts.

Use the [architecture] and [design] to orient changes. Reference-project conventions do not impose
Python-distribution packaging, runtime versions or publication destinations on this source package.
Keep reusable validation independent of any particular consumer's identity or environment.

## Agent Operating Model

Read applicable instructions, inspect Git status and preserve unrelated changes before editing.
Trace commands to Make, configuration to canonical metadata and automation claims to their YAML.
State assumptions and investigate failures without weakening the policies that exposed them.

Keep generated reports, warehouses, environments and exported bundles out of source edits. Work
within the authorized scope, explain any necessary expansion and keep the result reviewable.

## Repository Map

| Source | Ownership |
| --- | --- |
| `models/`, `tests/` | Shared transformations and SQL/data contracts |
| `fixtures/`, `scripts/demo.py` | Synthetic inputs and dedicated demo warehouse execution |
| `scripts/export_package.py` | Deterministic committed-source bundle and checksum pin |
| `scripts/check_release_records.py` | Project-neutral dated history and archive consistency |
| `scripts/check_release.py` | dbt/project/lock version adapter using the shared history checker |
| `qa/`, `qa/e2e/` | Default regression coverage and opt-in consumer installation |
| `Makefile`, `.make/` | Contributor interface, selected commands and reusable orchestration |
| `.github/actions/`, `.github/workflows/` | Setup, CI, delivery and optional evidence jobs |
| Root Markdown, `docs/`, `docs/releases/` | Entry points, owning guides and version-specific evidence |

## Development Policy

Follow [Contributing][contributing guide] for Python style, strict typing and NumPy public
docstrings. Keep fixtures synthetic and tests independent of credentials and live services. Use
related consumer suites when changing shared contracts and explain intentional differences.

Keep reusable Make rules under `.make`, with root variables selecting project commands before
includes. Put `.PHONY` immediately above each phony target. Keep checks read-only, setup explicit,
and generation separate from validation. An ordinary check must not repair source or install tools.

<a id="documentation-and-upstream-configuration"></a>

## Documentation Obligations

Follow the [documentation synchronization guide] and use Title Case headings while preserving
product names and code identifiers. Keep accurate file headers and bottom-of-document reference
links sorted by exact destination, then label. Prefer owning guides and shared procedures over
parallel copies. Update README and `Unreleased` for user-visible changes.

Preserve immutable source revisions, source/adopted hashes and reviewed adaptations in the upstream
manifests. Copied updates require provenance validation. Never rewrite copied Make fragments without
updating and validating their provenance. Keep current workflow claims aligned with source and
release-specific evidence in the archive; local results do not establish hosted success.

## Validation Commands

Use Make as the stable contributor interface. The [testing guide] owns focused check selection and
interpretation; [configuration] owns overrides. Documentation changes require `make docs-markdown`,
and copied updates require `make check-upstream-manifests`. Workflow changes also require
`make github-actions-pins` and `make actionlint` with the external validator explicitly installed.

Use `make check` for the complete ordinary gate when practical. Keep explicit environment setup,
network-dependent advisory queries and optional report generation separate from offline checks.

## Git and Automation

Use feature branches and reviewed pull requests targeting `develop`; stacked PRs may target an
earlier feature branch. Do not stage or commit implicitly. Never merge, tag, publish packages,
change visibility or repository rules without explicit authorization. Keep action references pinned
and permissions bounded. Do not dispatch hosted workflows or enable publication implicitly.
The [workflow map] owns trigger, permission and hosted-result boundaries.

## Release Readiness

For release preparation, run `make check-release RELEASE_VERSION=vMAJOR.MINOR.PATCH` and `make demo`.
Keep project, dbt and locked root versions aligned and follow the [release policy]. Source exports
read committed content; dirty-checkout checks do not establish an artifact containing uncommitted
changes. Preserve existing tags, reviewed consumer pins and warehouse data during recovery.

## Validation and Completion

Run checks appropriate to the changed boundary and report exact results and limitations. Verify
source claims and links after documentation edits. Keep local results, exported artifacts, hosted
checks and consumer migration evidence distinct. Do not treat a configured workflow as proof of
successful execution or enforced hosted settings.

## Completion Report

Lead with the implemented result and why it matters. Identify the affected sources, validation
performed and any failures or skipped checks. Explain limitations that affect review, including
uncommitted-source artifact boundaries. Report staging, commits, publication and external actions
only when actually performed and authorized.

[architecture]: ARCHITECTURE.md
[workflow map]: CI-CD-WORKFLOWS.md
[contributing guide]: CONTRIBUTING.md
[documentation synchronization guide]: CONTRIBUTING.md#documentation-synchronization
[release policy]: CONTRIBUTING.md#release-policy
[design]: DESIGN.md
[configuration]: docs/CONFIGURATION.md
[testing guide]: docs/TESTING.md
[agent workflow]: https://github.com/Dagitali/engineering/blob/main/development/agent-assisted-workflow.md
[task templates]: https://github.com/Dagitali/engineering/blob/main/templates/development-task.md
