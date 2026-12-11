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

- [Current Foundations](#current-foundations)
- [Near-Term Review](#near-term-review)
- [Future Scope](#future-scope)

## Current Foundations

Shared dbt weather models, synthetic fixtures, correction and deletion replay, deterministic
consumer exports and locked Python tooling form the v0.0.0 baseline.  Shared guardrails, disposable
consumer installation, dependency-boundary checks, Python coverage and isolated audit/inventory
interfaces support that baseline.  [Architecture] describes ownership and execution;
[release records][release archive] contain version-specific evidence.

## Near-Term Review

- Complete hosted Linux and macOS validation before claiming those CI results.
- Validate revised bundles in each consumer before updating its archive and pin.
- Review annotated-tag delivery and separately configure publication protections before enabling
  optional GitHub publication.
- Maintain copied configuration provenance and review dependency updates.

## Future Scope

Broader platform support, additional data sources and any stable compatibility commitment require
evidence and an explicit maintainer decision.  There is no fixed schedule.  Live service integration
and new publication destinations are separate proposals, not implicit consequences of this roadmap.

[Architecture]: ARCHITECTURE.md
[release archive]: docs/releases/README.md
