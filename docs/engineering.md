<!--
engineering.md
demo-dbt-travel/docs

Copyright © 2026 Dagitali LLC. All rights reserved.

Shared Engineering entry points and locally owned project contracts.

Responsibilities
- Link reusable procedures instead of maintaining parallel copies.
- Keep runtime, data, branch and release decisions in their owning project.

Maintainer Notes
- Shared guidance does not authorize external changes or replace local policy.
-->

# Shared Engineering Guidance

Popo and this project use Dagitali Engineering for reusable development and maintenance procedures.
Use the shared sources directly; keep implementation-specific commands and evidence beside the code.

- [Shared Procedures](#shared-procedures)
- [Retained Local Authority](#retained-local-authority)
- [Updates and Recovery](#updates-and-recovery)
- [Validation](#validation)

## Shared Procedures

| Need | Canonical Guidance | Local Inputs |
| --- | --- | --- |
| Set up a contributor session | [Developer onboarding] | [Development setup], selected environment and local quality gates |
| Coordinate implementation and review | [Change management] | [Change-impact map], affected interfaces and validation evidence |
| Scope and verify implementation | [Agent-assisted workflow] | Source, tests, [agent instructions] and accepted task scope |
| Review an interface change | [Interface evolution] | Accepted inputs, defaults, compatibility and consumer migration |
| Substantiate a technical claim | [Evidence inventory template] | Source revision, selected artifact and [Testing] results |
| Prepare and close out a release | [Release playbook] | [Release policy], source bundle, inventory and versioned records |
| Diagnose repository or CI failures | [Incident response] | Exact revision, failing command, staged snapshot and diagnostics |
| Coordinate required-check changes | [Required-check transition] | Observed hosted check names and separately authorized rule changes |

## Retained Local Authority

Community-health files, agent instructions, source-package contracts and versioned records remain
local, following Popo's documentation ownership model.  Link shared procedures directly; keep the
inputs and decisions that differ between consumers in their owning guide.

| Local Authority | Owned Decisions |
| --- | --- |
| [Contributing] | Branch routes, development conventions, release validation and recovery |
| [Configuration] | Runtime inputs, native policy and caller-selected tool commands |
| [Testing] | Test discovery, installation boundaries, coverage scope and evidence limits |
| [Architecture] and [Design] | Component ownership, data contracts and intentional differences |
| [Support] and [security policy] | Help channels, maintenance expectations and sensitive reporting |
| [release archive] | Version-specific compatibility and recorded validation |

Apply the shared procedures to this project's source-checkout and dbt bundle contracts. Shared
examples do not impose another project's runtime versions, package formats, branch routes,
maintenance promises or publication settings. Maintain existing tags and reviewed consumer pins.

## Updates and Recovery

Links follow Engineering's maintained `main` branch. Review shared guidance against local contracts
when adopting changes; follow the source's license and notices. Keep project-specific decisions in
local policy and version-specific evidence in the release archive.

Keep local paths and commands authoritative when applying shared examples.  If a shared change
cannot preserve a required local contract, review the difference explicitly and update the owning
policy.  Avoid introducing parallel local checklists solely to match another project's file layout.

## Validation

Run `make docs-markdown` for local paths and anchors and verify external sources separately.
Availability of a shared page does not establish hosted CI success, configured protections or
publication. This guide does not authorize dispatching workflows, staging, committing or changing
external systems.

[agent instructions]: ../AGENTS.md
[Architecture]: ../ARCHITECTURE.md
[Change-impact map]: ../ARCHITECTURE.md#change-impact-and-sources-of-truth
[Contributing]: ../CONTRIBUTING.md
[Development setup]: ../CONTRIBUTING.md#development-setup
[Release policy]: ../CONTRIBUTING.md#release-policy
[Design]: ../DESIGN.md
[security policy]: ../SECURITY.md
[Support]: ../SUPPORT.md
[Configuration]: CONFIGURATION.md
[Testing]: TESTING.md
[Agent-assisted workflow]: https://github.com/Dagitali/engineering/blob/main/development/agent-assisted-workflow.md
[Developer onboarding]: https://github.com/Dagitali/engineering/blob/main/development/onboarding.md
[Interface evolution]: https://github.com/Dagitali/engineering/blob/main/interfaces/evolution-checklist.md
[Change management]: https://github.com/Dagitali/engineering/blob/main/playbooks/change-management.md
[Release playbook]: https://github.com/Dagitali/engineering/blob/main/playbooks/release.md
[Incident response]: https://github.com/Dagitali/engineering/blob/main/runbooks/repository-ci-incident.md
[Required-check transition]: https://github.com/Dagitali/engineering/blob/main/runbooks/update-required-checks.md
[Evidence inventory template]: https://github.com/Dagitali/engineering/blob/main/templates/evidence-inventory.md
[release archive]: releases/README.md
