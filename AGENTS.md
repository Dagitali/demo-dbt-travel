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

- [Repository Boundaries](#repository-boundaries)
- [Development Policy](#development-policy)
- [Documentation and Upstream Configuration](#documentation-and-upstream-configuration)
- [Git and Automation](#git-and-automation)
- [Validation and Completion](#validation-and-completion)

## Repository Boundaries

Inspect Git status before editing and preserve unrelated changes.  Treat `pyproject.toml` as
canonical.  Keep the source layout, offline fixtures and source-checkout execution contract.
Consumers own orchestration, credentials and warehouse profiles.  Preserve shared model names and
data contracts across the three demos; validate their migration suites before changing contracts.

Use the [architecture] and [design] to orient changes.  Do not import Popo's Python-distribution
contract into this dbt source package.

## Development Policy

Follow [Contributing][contributing guide] for Python style and NumPy public docstrings.  Keep tests
free of live service requirements and use disposable fixture warehouses.  Do not weaken policies to
conceal failures.  Keep shared SQL and fixtures comparable across consumers; explain intentional
differences.

Mirror Popo's root-variable/include/project-target Make layout.  Keep reusable rules under `.make`
and put `.PHONY` immediately above each phony target.  Keep checks read-only and setup explicit.

## Documentation and Upstream Configuration

Use Title Case for Markdown headings at every level, preserving product names and code identifiers.
Follow the documented header and link conventions.  Update README and `Unreleased` for user-visible
changes; keep workflow claims aligned with their YAML and version-specific evidence in the release
archive.

Validate provenance on copied updates.  Preserve immutable source revisions, source/adopted hashes
and reviewed adaptations in `upstream.json` and `.make/upstream.json`.  Never rewrite copied Make
fragments without updating and validating their provenance.  Do not infer hosted results from local
checks.

## Git and Automation

Use feature branches and reviewed pull requests targeting `develop`; stacked PRs may target an
earlier feature branch.  Never merge, tag, publish packages, change visibility or repository rules
without explicit authorization.  Do not stage or commit implicitly.  Keep action references pinned
and permissions bounded.  Do not dispatch hosted workflows or enable publication implicitly.

## Validation and Completion

Run relevant checks and report exact results and limitations.  Use the [testing guide] for focused
checks and run `make check` before completion when practical.  Documentation changes require
`make docs-markdown`; copied updates require `make check-upstream-manifests`.  Workflow changes also
require immutable-pin validation and `actionlint` when available.

For release preparation, run `make check-release RELEASE_VERSION=vMAJOR.MINOR.PATCH` and `make
demo`.  Source exports read committed content; dirty-checkout checks do not establish an artifact
containing uncommitted changes.  Report hosted checks, consumer migrations and publication
separately from local results.  Explain files changed, preserved boundaries, failures and skipped
checks in the final response.

[architecture]: ARCHITECTURE.md
[contributing guide]: CONTRIBUTING.md
[design]: DESIGN.md
[testing guide]: docs/TESTING.md
