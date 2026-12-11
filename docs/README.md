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

- [README](../README.md): quick start and consumer installation.
- [Architecture](../ARCHITECTURE.md): ownership, data flow and trust boundaries.
- [Design](../DESIGN.md): design decisions and purposeful Popo differences.
- [Configuration](CONFIGURATION.md): runtime settings and raw-data contract.
- [Testing](TESTING.md): local checks, artifact evidence and limitations.
- [CI/CD](../CI-CD-WORKFLOWS.md): workflows, permissions and guarded delivery.
- [Shared Engineering](engineering.md): canonical development, release and recovery procedures.
- [Contributing](../CONTRIBUTING.md): development and release policy.
- [Support](../SUPPORT.md), [Security](../SECURITY.md) and
  [Code of Conduct](../CODE_OF_CONDUCT.md): help and participation.
- [Roadmap](../ROADMAP.md): readiness and future scope.
- [Release Archive](releases/README.md): versioned scope and validation.

## Canonical Sources

Use `pyproject.toml` for requirements and tool policy, `uv.lock` for resolved versions,
`dbt_project.yml` for dbt configuration and `.github/` for automation.  Documentation describes
these sources; it does not replace them or establish hosted configuration and execution results.
