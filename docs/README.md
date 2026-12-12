<!--
README.md
demo-dbt-travel/docs

Copyright © 2026 Dagitali LLC. All rights reserved.

Navigation for project documentation and canonical sources.

Responsibilities
- Direct readers to configuration, testing and operational guides.
- Keep detailed policy in its owning document.

Maintainer Notes
- Keep behavior and documentation aligned with canonical project sources.
-->

# Documentation

- [Document Scope](#document-scope)
- [Start Here](#start-here)
- [Validate Documentation](#validate-documentation)
- [Guides](#guides)
- [Topic Indexes](#topic-indexes)
- [Related Repository Documents](#related-repository-documents)
- [Canonical Sources](#canonical-sources)

## Document Scope

Reusable development and maintenance procedures are linked through [engineering guidance], as in
Popo.  This checkout retains the commands, configuration, data contracts and evidence for its dbt
source package.  Keep reusable procedures in their shared source and project-specific decisions
beside the implementation.

Current source, tests, workflows and maintained guides describe present behavior.  The
[release archive] preserves version-specific scope and validation.  [Contributing] owns development
and release policy; [Support] owns help and maintenance expectations.

## Start Here

| Need | Document |
| --- | --- |
| Choose a starting point | [Getting started] |
| Run the standalone demo | [Quickstart] |
| Set up contributor tools | [Developer onboarding] and [development setup] |
| Configure inputs or override commands | [Configuration reference] |
| Understand ownership and data flow | [Architecture] and [Design] |
| Assess affected sources and validation | [change-impact map] |
| Select focused tests and interpret results | [Testing] |
| Export a committed source bundle | [consumer export procedure] |
| Validate the selected bundle in a consumer | [installation guide] |
| Coordinate implementation and review | [Change management] and [engineering guidance] |
| Substantiate a technical claim | [Evidence inventory template] |
| Work with an automated agent | [agent instructions], [agent workflow] and [task templates] |
| Diagnose CI failures | [engineering guidance] |
| Prepare a release | [release policy] and [release archive] |
| Inspect changes and future scope | [Changelog] and [Roadmap] |
| Get help or report a sensitive issue | [Support] and [security policy] |

## Validate Documentation

After explicit tool installation, run from the repository root:

```console
make docs-markdown
```

The native Popo checker validates local destinations, heading/HTML anchors and supported reference
syntax.  Undefined full/collapsed references and conflicting definitions fail validation.  Shortcut,
nested and escaped syntax is not fully parsed; review rendered content as well as checker results.
External availability and factual claims require separate verification.  Markdown is the maintained
documentation format; generated reports and exports are build outputs.

Use bottom-of-document reference definitions sorted by exact destination, then label, following
[documentation conventions].  Keep versioned records aligned with their dated changelog entries.
Documentation and configured workflows do not establish a tag, publication or consumer adoption.

## Guides

- [Configuration reference]: runtime inputs, native policy, command overrides and source exports.
- [Testing]: check selection, default/installation suites, Python coverage and artifact evidence.
- [Workflow map]: triggers, setup, permissions, compatibility checks and guarded source delivery.
- [engineering guidance]: shared procedures and locally owned policy boundaries.
- [release archive]: versioned compatibility, validation and recovery records.

## Topic Indexes

- The [release archive] groups version-specific compatibility, validation and recovery records.
- [engineering guidance] indexes shared planning, agent collaboration, release and incident-response
  procedures and identifies the local guides that own this repository's policy.

## Related Repository Documents

- [Project overview]: quick start and consumer entry points.
- [Architecture] and [Design]: component ownership, data flow, decisions and intentional differences.
- [Contributing] and [agent instructions]: development, review and validation guidance.
- [Support], [security policy] and [Code of Conduct]: help, sensitive reporting and participation.
- [Changelog] and [Roadmap]: versioned changes and active readiness work.

## Canonical Sources

| Source | Authority |
| --- | --- |
| `pyproject.toml` | Project identity, runtime requirements, Python tooling and Popo policy |
| `uv.lock` | Resolved contributor and isolated tool-group dependencies |
| `dbt_project.yml`, `models/`, `tests/`, `fixtures/` | Package settings, SQL/data contracts and synthetic input |
| `Makefile`, `.make/` | Project-selected commands and reusable orchestration |
| `.github/` | Declared hosted workflow/action interfaces and repository configuration |
| `CONTRIBUTING.md` | Local development, branch and release policy |
| `docs/releases/` | Version-specific scope and recorded evidence |

Guides explain these sources and link reusable procedures; executable configuration remains
authoritative.

[agent instructions]: ../AGENTS.md
[Architecture]: ../ARCHITECTURE.md
[change-impact map]: ../ARCHITECTURE.md#change-impact-and-sources-of-truth
[Changelog]: ../CHANGELOG.md
[Workflow map]: ../CI-CD-WORKFLOWS.md
[installation guide]: ../CI-CD-WORKFLOWS.md#disposable-installation
[Code of Conduct]: ../CODE_OF_CONDUCT.md
[Contributing]: ../CONTRIBUTING.md
[development setup]: ../CONTRIBUTING.md#development-setup
[release policy]: ../CONTRIBUTING.md#release-policy
[documentation conventions]: ../CONTRIBUTING.md#source-and-documentation-style
[Design]: ../DESIGN.md
[Project overview]: ../README.md
[Getting started]: ../README.md#getting-started
[Quickstart]: ../README.md#quick-start
[consumer export procedure]: ../README.md#reproducible-consumer-export
[Roadmap]: ../ROADMAP.md
[security policy]: ../SECURITY.md
[Support]: ../SUPPORT.md
[Configuration reference]: CONFIGURATION.md
[Testing]: TESTING.md
[engineering guidance]: engineering.md
[agent workflow]: https://github.com/Dagitali/engineering/blob/main/development/agent-assisted-workflow.md
[Developer onboarding]: https://github.com/Dagitali/engineering/blob/main/development/onboarding.md
[Change management]: https://github.com/Dagitali/engineering/blob/main/playbooks/change-management.md
[task templates]: https://github.com/Dagitali/engineering/blob/main/templates/development-task.md
[Evidence inventory template]: https://github.com/Dagitali/engineering/blob/main/templates/evidence-inventory.md
[release archive]: releases/README.md
