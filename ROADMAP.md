<!--
ROADMAP.md
demo-dbt-travel

Copyright © 2026 Dagitali LLC. All rights reserved.

Current foundations and evidence needed for future scope decisions.

Responsibilities
- Distinguish implemented foundations from pending readiness work.
- Keep future commitments subject to explicit maintainer decisions.

Maintainer Notes
- Keep behavior and documentation aligned with canonical project sources.
-->

# Roadmap

This is the active roadmap for planning and readiness.  Priorities depend on consumer evidence
rather than a fixed schedule.  The [README] describes current capabilities; the [release archive]
owns version-specific scope and validation.  Keep completed work in those records and current
priorities here.

- [Current Foundations](#current-foundations)
- [Near-Term Review](#near-term-review)
- [Before Broader Publication](#before-broader-publication)
- [Future Opportunities](#future-opportunities)

## Current Foundations

- Shared dbt transformations with synthetic incremental replay, correction and deletion fixtures.
- Deterministic committed-source exports with reviewed revision and checksum pins.
- Locked contributor tools, native repository guardrails and reusable Make interfaces.
- Default regression checks and separate disposable consumer installation tests.
- Isolated dependency-boundary, coverage, advisory-audit and runtime-inventory interfaces.
- Maintained Markdown guides, shared procedures and version-specific release records.

These describe the current source.  Consult the [release archive] before assuming that a particular
tag contains every capability in the development line.  [Architecture] owns component boundaries;
[Design] records the compatibility and configuration choices.

## Near-Term Review

- Review hosted platform and dependency-boundary results before extending compatibility claims.
- Validate each revised bundle in its owning consumer before updating archives and pins.
- Maintain copied configuration provenance and review dependency/tool updates.
- Keep commands, configuration, diagnostics and documentation synchronized using
  [shared Engineering guidance]. Use the [interface checklist] to assess compatibility changes and
  prioritize small, sanitized reproductions of demonstrated consumer gaps.

## Before Broader Publication

Export and test the final reviewed source commit; the archive and pin must identify that commit.
Review annotated-tag delivery and configure the required publication protections before enabling
optional GitHub publication.  The [release policy] and [workflow map] own those gates.

Additional publication destinations require explicit scope, ownership and artifact-installation
evidence. Before claiming stable support, define the compatibility boundary, deprecation policy and
representative consumer validation. The [support guide] owns current maintenance expectations.
Workflow declarations do not establish hosted protections; no package-index publication is configured.

## Future Opportunities

Additional data sources, orchestration integrations and supported platforms depend on demonstrated
consumer requirements.  Preserve shared model names and data contracts when evaluating them; keep
consumer-specific configuration in the owning consumer.  Live-service integration and new delivery
formats are separate proposals rather than implied release commitments.

[Architecture]: ARCHITECTURE.md
[workflow map]: CI-CD-WORKFLOWS.md
[release policy]: CONTRIBUTING.md#release-policy
[Design]: DESIGN.md
[README]: README.md
[support guide]: SUPPORT.md
[shared Engineering guidance]: docs/engineering.md
[release archive]: docs/releases/README.md
[interface checklist]: https://github.com/Dagitali/engineering/blob/main/interfaces/evolution-checklist.md
