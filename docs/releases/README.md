<!--
README.md
demo-travel-dbt/docs/releases

Copyright © 2026 Dagitali LLC. All rights reserved.

Release archive index and maintenance conventions.

Responsibilities
- Index versioned records and preserve their evidence boundaries.
- Keep release operations distinct from documentation preparation.

Maintainer Notes
- Keep behavior and documentation aligned with canonical project sources.
-->

# Release Notes Archive

Release records describe scope, compatibility, validation and recovery.  See the
[changelog](../../CHANGELOG.md) for concise history and the
[release policy](../../CONTRIBUTING.md#release-policy) for preparation steps.

- [v0.0.0](v0.0.0.md) — 2026-12-09: Initial reusable dbt models, synthetic fixture harness and
  deterministic consumer exports.

- [Evidence Boundaries](#evidence-boundaries)
- [Maintaining the Archive](#maintaining-the-archive)

## Evidence Boundaries

The initial release is documented in released form at the maintainer's request, following Popo's
release archive conventions.  This date identifies the release record; it is not a verified tag
date.  Local checks describe the checkout tested and do not establish tagged artifacts, hosted CI
success or publication.

## Maintaining the Archive

Keep entries newest first.  Add `vMAJOR.MINOR.PATCH.md` with each dated changelog entry and record
exact validation results and limitations.  Preserve historical results; later checks do not repair
an earlier tagged tree.  Record tagging and publication only when separately authorized and
verified.
