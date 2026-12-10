<!--
DESIGN.md
demo-travel-dbt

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
[Upstream provenance](upstream.json) identifies copied configuration; `.make/upstream.json`
independently records shared Make fragments.  Checks do not update these copies or install
dependencies implicitly.

Purposeful differences remain: Python 3.13 only, uv's lockfile, a static canonical version and dbt
source bundles rather than Git-derived Python wheels.  CI validates Linux and macOS; Windows support
is not claimed.  No new live weather or cloud requirements are introduced.  No fixed release cadence
or maintenance window is promised.

## Change Review

Keep generic rules in `.make` and project commands in the root Makefile.  Locally authored
`.make/source.mk` accepts command overrides; only copied fragments belong in the upstream manifest.
Shared setup accepts caller settings and version files, PR policy uses configured routing rules, and
release records use version headings with arbitrary project display names.  Preserve copied hashes
and record reviewed adaptations when syncing configuration.  Add focused tests for changed behavior,
document consumer effects and keep subsequent work in `Unreleased` until a new release is agreed.
