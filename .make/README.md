<!--
README.md
demo-dbt-travel/.make

Copyright © 2026 Dagitali LLC. All rights reserved.

Make include composition, caller overrides and provenance boundaries.

Responsibilities
- Explain reusable rule ownership and explicit setup.
- Distinguish copied upstream fragments from locally authored rules.

Maintainer Notes
- Keep project-specific commands in the root Makefile.
-->

# Make Include Architecture

The [Makefile] selects project defaults, loads reusable includes and defines project targets.  This
index describes ownership; maintained configuration and contributor guides own detailed setup,
overrides and provenance procedures.

- [Rule Ownership](#rule-ownership)
- [Environment Selection](#environment-selection)
- [Command Overrides](#command-overrides)
- [Provenance](#provenance)

## Rule Ownership

| Include | Responsibility |
| --- | --- |
| `common.mk` | Check/build composition and the common contributor interface |
| `python.mk` | Explicit Python environment setup, reporting and quality tools |
| `policy.mk` | Caller-selected Popo policy commands |
| `source.mk` | Lock validation, committed-source export and release-record gates |
| `evidence.mk` | Separate runtime/inventory setup and report generation |
| `dependencies.mk` | Explicit dependency-boundary setup and prepared-environment checks |
| `audit.mk` | Separate runtime export, audit-tool preparation and advisory queries |

## Environment Selection

The [runtime settings] own interpreter selection and explicit installation.  Shared rules reuse
caller-selected environments; ordinary validation uses prepared tools.  The [testing guide] owns
coverage and installation evidence, including subprocess and committed-source boundaries.

## Command Overrides

The [configuration reference] lists supported variables, defaults and source-export inputs.  Select
project commands in the root [Makefile] before including reusable rules.  Keep package names,
artifact layouts, test discovery and report formats in caller configuration.

## Provenance

The [provenance policy] owns copied-file review and synchronization.  `.make/upstream.json` records
copied fragments; the root manifest records other adopted configuration.  Authored includes remain
under local review.  Preserve immutable source hashes and validate adopted bytes after changes.

[provenance policy]: ../CONTRIBUTING.md#make-and-upstream-configuration
[Makefile]: ../Makefile
[configuration reference]: ../docs/CONFIGURATION.md#contributor-command-overrides
[runtime settings]: ../docs/CONFIGURATION.md#runtime-and-environment
[testing guide]: ../docs/TESTING.md
