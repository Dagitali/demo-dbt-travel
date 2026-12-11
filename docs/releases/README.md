<!--
README.md
demo-dbt-travel/docs/releases

Copyright © 2026 Dagitali LLC. All rights reserved.

Release archive index and maintenance conventions.

Responsibilities
- Index versioned records and preserve their evidence boundaries.
- Keep release operations distinct from documentation preparation.

Maintainer Notes
- Keep behavior and documentation aligned with canonical project sources.
-->

# Release Notes Archive

Release records describe scope, compatibility, validation and recovery.  See the [changelog] for
concise history and the [release policy] for preparation steps.

- [v0.0.0](v0.0.0.md) — 2026-12-11: Initial `demo-dbt-travel` release with shared dbt models,
  deterministic source delivery, isolated consumer tests and configurable contributor/CI tooling.

- [Evidence Boundaries](#evidence-boundaries)
- [Maintaining the Archive](#maintaining-the-archive)

## Evidence Boundaries

The initial release is documented in released form at the maintainer's request.  The date identifies
this prepared release record; it is not a verified tag or publication date.  Validation entries
identify the source and environment tested.  Local results do not establish hosted job success,
publication or downstream adoption.

## Maintaining the Archive

Keep entries newest first.  Add `vMAJOR.MINOR.PATCH.md` with each dated changelog entry and record
exact validation results and limitations.  Preserve records after actual release integration; later
checks do not repair an earlier tagged tree.  Record tagging and publication only when separately
authorized and verified.

[changelog]: ../../CHANGELOG.md
[release policy]: ../../CONTRIBUTING.md#release-policy
