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
- [Local Authority](#local-authority)
- [Updates and Validation](#updates-and-validation)

## Shared Procedures

| Need | Canonical Guidance | Local Inputs |
| --- | --- | --- |
| Scope and verify implementation | [Agent-assisted workflow] | Source, tests, [agent instructions] and accepted task scope |
| Prepare and close out a release | [Release playbook] | [Release policy], source bundle, inventory and versioned records |
| Diagnose repository or CI failures | [Incident response] | Exact revision, failing command, staged snapshot and diagnostics |
| Coordinate required-check changes | [Required-check transition] | Observed hosted check names and separately authorized rule changes |

## Local Authority

[Contributing] owns branch routes, Python and documentation conventions, validation commands and
release safeguards. [Configuration] owns project settings and native Popo policy selection.
[Testing] distinguishes default checks, installation tests and inventory evidence. Architecture,
consumer data contracts, support boundaries and historical release records stay in this repository.

Apply the shared procedures to this project's source-checkout and dbt bundle contracts. Shared
examples do not impose another project's runtime versions, package formats, branch routes,
maintenance promises or publication settings. Maintain existing tags and reviewed consumer pins.

## Updates and Validation

Links follow Engineering's maintained `main` branch. Review shared guidance against local contracts
when adopting changes; follow the source's license and notices. Keep project-specific decisions in
local policy and version-specific evidence in the release archive. Do not create duplicate local
checklists just to preserve a copied document structure.

Run `make docs-markdown` for local paths and anchors and verify external sources separately.
Availability of a shared page does not establish hosted CI success, configured protections or
publication. This guide does not authorize dispatching workflows, staging, committing or changing
external systems.

[agent instructions]: ../AGENTS.md
[Contributing]: ../CONTRIBUTING.md
[Release policy]: ../CONTRIBUTING.md#release-policy
[Configuration]: CONFIGURATION.md
[Testing]: TESTING.md
[Agent-assisted workflow]: https://github.com/Dagitali/engineering/blob/main/development/agent-assisted-workflow.md
[Release playbook]: https://github.com/Dagitali/engineering/blob/main/playbooks/release.md
[Incident response]: https://github.com/Dagitali/engineering/blob/main/runbooks/repository-ci-incident.md
[Required-check transition]: https://github.com/Dagitali/engineering/blob/main/runbooks/update-required-checks.md
