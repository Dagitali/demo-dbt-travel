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

- [Project Guides](#project-guides)
- [Canonical Sources](#canonical-sources)

## Project Guides

- [README][Project overview]: quick start and consumer installation.
- [Architecture]: ownership, data flow and trust boundaries.
- [Design]: design decisions and purposeful Popo differences.
- [Configuration][Configuration reference]: runtime settings and raw-data contract.
- [Testing]: local checks, artifact evidence and limitations.
- [CI/CD]: workflows, permissions and guarded delivery.
- [Shared Engineering][engineering guidance]: canonical development, release and recovery procedures.
- [Contributing]: development and release policy.
- [Support], [Security] and
  [Code of Conduct][Code of Conduct]: help and participation.
- [Roadmap]: readiness and future scope.
- [Release Archive]: versioned scope and validation.

## Canonical Sources

Use `pyproject.toml` for requirements and tool policy, `uv.lock` for resolved versions,
`dbt_project.yml` for dbt configuration and `.github/` for automation.  Documentation describes
these sources; it does not replace them or establish hosted configuration and execution results.

[Architecture]: ../ARCHITECTURE.md
[CI/CD]: ../CI-CD-WORKFLOWS.md
[Code of Conduct]: ../CODE_OF_CONDUCT.md
[Contributing]: ../CONTRIBUTING.md
[Design]: ../DESIGN.md
[Project overview]: ../README.md
[Roadmap]: ../ROADMAP.md
[Security]: ../SECURITY.md
[Support]: ../SUPPORT.md
[Configuration reference]: CONFIGURATION.md
[Testing]: TESTING.md
[engineering guidance]: engineering.md
[release archive]: releases/README.md
