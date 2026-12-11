<!--
DESIGN.md
demo-dbt-travel

Copyright © 2026 Dagitali LLC. All rights reserved.

Design decisions, reusable conventions and consumer-owned policy.

Responsibilities
- Explain source-package delivery and incremental correctness.
- Keep reusable tooling independent of project-specific configuration.

Maintainer Notes
- Keep behavior and documentation aligned with canonical project sources.
-->

# Design

- [Source Package and Consumer Ownership](#source-package-and-consumer-ownership)
- [Incremental Correctness](#incremental-correctness)
- [Contributor and Automation Conventions](#contributor-and-automation-conventions)
- [Intentional Differences From Popo](#intentional-differences-from-popo)
- [Change Review](#change-review)

## Source Package and Consumer Ownership

The reusable deliverable is a dbt source bundle.  Python scripts run from the checkout;
`tool.uv.package = false` intentionally avoids a Python installation contract.  Consumer archives
remain pinned to a full reviewed Git commit and verified by SHA-256, allowing explicit setup without
adjacent clones or shared cross-repository credentials.

## Incremental Correctness

Observation identity combines the station and UTC timestamp.  The selected `partition_date` is
deleted before incremental insertion so replay incorporates corrections and removes upstream
deletions.  Null measurements remain explicit; weather screening indicates exposure rather than
actual flight disruption.

Model names, raw columns and SQL contracts are shared with three orchestration demos.  Validate
migration suites in those repositories when changing the contract.  This repository's tests do not
establish their compatibility independently.

## Contributor and Automation Conventions

Popo supplies the reference conventions for documentation, file headers, editor settings, Make
composition, hook entry points, dependency review, CI and guarded release publication.
[Upstream provenance] identifies copied configuration; `.make/upstream.json` independently records
shared Make fragments.  Checks do not update these copies or install dependencies implicitly.

## Intentional Differences From Popo

Adopt shared conventions through configuration and command overrides.  Retain differences required
by the consumer contract rather than importing another project's package or support policy.

| Boundary | Shared Convention | Local Choice and Authority |
| --- | --- | --- |
| Runtime support | Metadata declares supported versions; CI exercises them | Python 3.13 only in `pyproject.toml` and `.python-version`; Linux/macOS workflow coverage, with no Windows support claim |
| Setup | Explicit, isolated installation with dependency verification | Locked uv dependency groups and `tool.uv.package = false`; no editable Python distribution |
| Source identity | Validate versioned metadata, immutable source and checksums | Static project version aligned with dbt and the lockfile; Git-commit-pinned dbt archives |
| Installation | Test the selected artifacts in a disposable consumer | dbt local-package installation; consumer-owned profiles and orchestration |
| Tool selection | Reusable Make rules dispatch caller-selected commands | Root commands choose uv for setup, package reporting, inventory and auditing |
| Local/CI checks | Delegate to the same Make and Popo policy interfaces | `qa/` holds Python regression tests; `tests/` holds dbt SQL contracts |
| Publication | Separate validation from optional guarded publication | Source archives and runtime inventory; no package-index publication |
| Provenance | Preserve immutable source hashes and reviewed adaptations | Copied files appear in upstream manifests; authored Make modules remain locally maintained |

The [configuration guide][configuration reference] owns inputs and overrides; the [workflow map]
owns triggers, permissions and evidence limits.  Popo's adjacent checkout is a comparison source,
not a runtime dependency.  Tests use synthetic data without live weather or cloud requirements.  No
fixed release cadence or maintenance window is promised.

## Change Review

Keep generic rules in `.make` and project commands in the root Makefile.  Locally authored
`.make/source.mk` accepts command overrides; only copied fragments belong in the upstream manifest.
The source exporter accepts caller-selected Git roots, repository identity, package paths and output
names; its defaults retain existing archive bytes and consumer pin fields.  Custom selections stay
the caller's consumer contract rather than becoming shared hardcoded project names.  Shared setup
accepts caller settings and version files, PR policy uses configured routing rules, and release
records use version headings with arbitrary project display names.  Preserve copied hashes and
record reviewed adaptations when syncing configuration.  Add focused tests for changed behavior,
document consumer effects and keep subsequent work in `Unreleased` until a new release is agreed.

[workflow map]: CI-CD-WORKFLOWS.md
[configuration reference]: docs/CONFIGURATION.md
[Upstream provenance]: upstream.json
