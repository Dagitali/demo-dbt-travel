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

This document records the reusable constraints and compatibility choices of the dbt source package.
[Architecture] describes the resulting components, execution flow and change-impact boundaries.

- [Goals and Non-Goals](#goals-and-non-goals)
- [Public Interface](#public-interface)
  - [Source Package and Consumer Ownership](#source-package-and-consumer-ownership)
- [Configuration Strategy](#configuration-strategy)
  - [Contributor and Automation Conventions](#contributor-and-automation-conventions)
- [Incremental Correctness](#incremental-correctness)
- [Testing and Change Safety](#testing-and-change-safety)
- [Intentional Differences From Popo](#intentional-differences-from-popo)
- [Decision Recording and Evolution](#decision-recording-and-evolution)
  - [Change Review](#change-review)

## Goals and Non-Goals

Provide reusable dbt models, deterministic source delivery and comparable synthetic fixtures across
consumers.  Keep data ownership and consumer policy explicit.  Shared contributor tooling should be
configurable through native policy or caller-selected commands.

Live weather acquisition, orchestration services, credential management, warehouse operations and
new publication destinations require their own scope decisions.  A Python wheel or source
distribution is outside this source package's delivery contract.

## Public Interface

The documented raw columns, model names, dbt variables, source-export options and pin fields are
compatibility considerations.  Review accepted inputs, defaults, output contents and failure
behavior together when changing them.  A stricter validator can affect consumers even when command
names remain unchanged. Use the [interface checklist] for compatibility and migration review.
Python helpers execute from the checkout; they do not establish an installed library API.

### Source Package and Consumer Ownership

The deliverable is a dbt source bundle.  `tool.uv.package = false` preserves source-checkout
execution.  Archives identify a full reviewed Git commit and SHA-256, allowing explicit installation
without an adjacent clone or cross-repository credentials.  Consumers own profiles, orchestration,
installation policy and migration verification.

The default exporter preserves existing archive names, package prefix and pin fields.  Optional
checkout, identity, path and output-name settings support other consumers.  The
[configuration reference] owns their inputs and limits; custom layouts require their own consumer
validation.

## Configuration Strategy

Treat `pyproject.toml` as canonical for identity, dependencies, Python tooling and native Popo
policy; `uv.lock` selects the contributor environment.  Keep the static version aligned with dbt and
the locked root identity.  Dependency minimum fixtures mirror canonical runtime lower bounds.

The root Makefile selects project defaults before loading reusable rules. Shared rules dispatch
caller-selected commands, keep setup explicit and preserve ordinary checks without implicit
installation or source repair. Preserve intentional domain choices: source archives, warehouse
profiles, test discovery and report scope remain explicit project/consumer inputs.

### Contributor and Automation Conventions

Popo supplies the reference conventions for documentation, headers, editor/Git settings, Make
composition, hooks, dependency review and guarded release publication.  Native validators keep the
implementation reusable while local settings select this repository's policy.

[Upstream provenance] records adopted configuration; `.make/upstream.json` separately records copied
Make fragments.  Preserve immutable source revisions and source hashes, then record reviewed local
adaptations.  Locally authored modules stay under normal review rather than being represented as
upstream copies.  The [workflow map] owns declared hosted behavior.

## Incremental Correctness

Observation identity combines the station and UTC timestamp.  The selected `partition_date` is
deleted before incremental insertion so replay incorporates corrections and removes upstream
deletions.  Null measurements remain explicit; weather screening indicates exposure rather than
actual flight disruption.

Model names, raw columns and SQL contracts are shared with downstream consumers. Validate their
migration suites when changing the contract. Standalone tests do not establish each consumer's
compatibility independently.

## Testing and Change Safety

Keep regression tests synthetic and independent of credentials and live services.  Cover successful,
invalid and boundary inputs, plus preservation of source bytes where a command is read-only.  Use
focused checks while iterating and the ordinary quality gate before completion.

Source delivery changes also need deterministic exports and exact-artifact installation outside the
checkout.  Code coverage is diagnostic and applies to checkout scripts.  Documentation uses Markdown
link/anchor validation and source-backed claims.  The [testing guide] owns command selection;
[release policy] owns versioned release evidence and recovery.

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

The [configuration reference] owns inputs and overrides; the [workflow map] owns triggers,
permissions and evidence limits. Reference-project source informs reviewed conventions without
becoming a runtime dependency on an adjacent checkout.  No fixed release cadence or maintenance window is promised.

## Decision Recording and Evolution

Record accepted interface decisions in the owning maintained guide and changelog. Keep reusable
procedures linked through [engineering guidance] and the [interface checklist]; keep version-specific
evidence in the release archive.  Document intentional compatibility changes and migration requirements with their release.

### Change Review

Establish the consumer need, accepted inputs and defaults before extending an interface.  Prefer
optional settings where they preserve existing behavior.  Cover valid, invalid and boundary cases;
update the owning configuration, tests and documentation together.  Preserve source/data contracts,
immutable pins and explicit setup boundaries.

The [contributing guide] owns review and synchronization policy.  Keep subsequent user-visible work
under `Unreleased` until a new release is agreed.  This design records rationale; it does not create
another release or operational checklist.

[Architecture]: ARCHITECTURE.md
[workflow map]: CI-CD-WORKFLOWS.md
[contributing guide]: CONTRIBUTING.md
[release policy]: CONTRIBUTING.md#release-policy
[configuration reference]: docs/CONFIGURATION.md
[testing guide]: docs/TESTING.md
[engineering guidance]: docs/engineering.md
[interface checklist]: https://github.com/Dagitali/engineering/blob/main/interfaces/evolution-checklist.md
[Upstream provenance]: upstream.json
