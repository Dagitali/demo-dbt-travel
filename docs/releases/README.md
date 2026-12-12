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

- [0.1 Series](#01-series)
- [Initial Scaffold](#initial-scaffold)
- [Reading the Records](#reading-the-records)
  - [Evidence Boundaries](#evidence-boundaries)
  - [Release Operations](#release-operations)
- [Maintaining the Archive](#maintaining-the-archive)

## 0.1 Series

- [v0.1.5](v0.1.5.md) — 2026-12-11: Shared release validation, native guardrail coverage and Markdown alignment.
- [v0.1.4](v0.1.4.md) — 2026-12-11: Release-branch tag validation and explicit CD gate diagnostics.
- [v0.1.3](v0.1.3.md) — 2026-12-11: Locked setup, minimum-constraint/provenance and release-version repairs.
- [v0.1.2](v0.1.2.md) — 2026-12-11: Historical SBOM declaration update; records its stale-lock limitation.
- [v0.1.1](v0.1.1.md) — 2026-12-11: Historical fixture-only update; records the supported-minimum mismatch.

## Initial Scaffold

- [v0.0.0](v0.0.0.md) — 2026-12-11: Initial `demo-dbt-travel` release with shared dbt models,
  deterministic source delivery, isolated consumer tests and configurable contributor/CI tooling.

## Reading the Records

Records describe a version's highlights, scope, compatibility, support, validation, deployment and
rollback.  Reusable contributor procedures remain in their owning guides; release records retain the
specific results and limitations for that source revision.

### Evidence Boundaries

Prepared releases are documented in released form at the maintainer's request.  Historical tag
records identify their source commits; prepared release dates do not establish publication.
Validation entries identify the source and environment tested.  Local results do not establish
hosted job success, publication or downstream adoption.

### Release Operations

The [release policy] owns validation and delivery safeguards; the [release playbook] owns shared
preparation and closeout procedures.  The current workflow validates annotated source tags and makes
GitHub publication an explicit opt-in; the [workflow map] owns the exact branch and permission
gates.  Preserve existing tags and use follow-up releases for fixes.  Workflow declarations and
Markdown changes do not establish publication or hosted enforcement.

## Maintaining the Archive

Use the shared [release notes template] for record structure, adapting artifact and compatibility
sections to this source package rather than introducing Python-distribution requirements.

Keep entries newest first within each version series.  Use the main sections Highlights, Change
Scope, Compatibility and Configuration, Support Boundary, Validation, Deployment and Rollback, and
Known Limitations and Follow-Up, matching Popo's record structure.  Include Breaking Changes and
Deprecations below compatibility.  Preserve specialized sections and historical evidence; a newer
check result must not be attributed to an older tagged tree.

Keep subsequent work under `Unreleased` until another candidate is agreed.  Add
`vMAJOR.MINOR.PATCH.md` with each dated changelog entry and record exact validation results and
limitations.  Preserve records after actual release integration; later checks do not repair an
earlier tagged tree.  Record tagging and publication only when separately authorized and verified.

[changelog]: ../../CHANGELOG.md
[workflow map]: ../../CI-CD-WORKFLOWS.md#tagged-source-delivery
[release policy]: ../../CONTRIBUTING.md#release-policy
[release playbook]: https://github.com/Dagitali/engineering/blob/main/playbooks/release.md
[release notes template]: https://github.com/Dagitali/engineering/blob/main/templates/releases/python-package.md
