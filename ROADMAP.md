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

Shared dbt weather models, synthetic correction/deletion replay, deterministic source exports and
locked Python tooling form the maintained source-package foundation.  Shared guardrails, disposable
consumer installation, dependency-boundary checks, Python coverage and isolated audit/inventory
interfaces support it.  [Architecture] describes ownership and execution; [Design] records reusable
conventions and intentional consumer boundaries.

## Near-Term Review

- Collect hosted Linux/macOS results before claiming those platform checks passed.
- Validate each revised bundle in its owning consumer before updating archives and pins.
- Maintain copied configuration provenance and review dependency/tool updates.
- Keep commands, configuration, diagnostics and documentation synchronized using
  [shared Engineering guidance].  Prioritize small, sanitized reproductions of demonstrated gaps.

## Before Broader Publication

Export and test the final reviewed source commit; the archive and pin must identify that commit.
Review annotated-tag delivery and configure the required publication protections before enabling
optional GitHub publication.  The [release policy] and [workflow map] own those gates.

New publication destinations, broader platform claims and stable maintenance commitments need
explicit scope decisions and evidence.  Existing workflow declarations do not authorize publication
or establish hosted protection.  No package-index publication is configured.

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
[shared Engineering guidance]: docs/engineering.md
[release archive]: docs/releases/README.md
