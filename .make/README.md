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

- [Rule Ownership](#rule-ownership)
- [Environment Selection](#environment-selection)
- [Command Overrides](#command-overrides)
- [Provenance](#provenance)

## Rule Ownership

The root Makefile selects variables, includes shared rules, then defines project commands.
`common.mk` composes checks and builds, `python.mk` handles explicit environment setup and Python
tooling, and `policy.mk` exposes caller-selected Popo checks, including `file-headers` and
`automation-contracts`.  Locally authored `source.mk` provides configurable lock checks, source
exports and release-record gates.  Locally authored `evidence.mk` provides explicit isolated
inventory setup and report generation.  `dependencies.mk` separates compatibility setup from tests;
`audit.mk` separates runtime requirements export and auditor installation from advisory queries.
Each phony target has an adjacent `.PHONY` declaration.

## Environment Selection

`PY` bootstraps Python using uv and the project's version file.  `PYTHON` selects an active
environment when present, otherwise the managed `VENV_DIR` interpreter.  That selection remains
valid when setup creates the environment during the same Make invocation.  The fixture harness
invokes dbt beside its interpreter.  Setup is explicit; ordinary checks never sync environments or
rewrite sources.

`make report-environment` reports the selected Python version and dispatches
`ENVIRONMENT_REPORT_COMMAND` without setup.  The shared default uses pip; this checkout selects uv
to list packages without requiring pip inside the managed environment.  `show-venv` remains usable
before installation because it only describes path selection.

`make test-coverage` separately dispatches `COVERAGE_COMMAND` and prepares the caller-selected data
and report directories.  The root owns source scope, subprocess collection and report formats;
shared rules neither install tools nor impose a coverage threshold.  Ordinary checks retain their
existing composition.

## Command Overrides

Caller-selected commands keep these rules reusable without assuming package names, export filenames
or test layouts.  The root selects `LOCK_CHECK_COMMAND`, `DIST_BUILD_COMMAND`,
`RELEASE_CHANGELOG_COMMAND`, `RELEASE_RECORDS_COMMAND`, `CHECK_RELEASE_TARGETS` and the project
test/demo commands.  See the [configuration reference].

`make dist SOURCE_REVISION=FULL_COMMIT SOURCE_DIST_DIR=DIR` exports into an explicit directory.
`make build` delegates to `dist`.  Neither target deletes unrelated artifacts, installs tools or
publishes anything.

`SOURCE_ROOT`, `SOURCE_REPOSITORY`, `SOURCE_PREFIX`, `SOURCE_ARCHIVE_NAME`, `SOURCE_PIN_NAME` and
`SOURCE_PATHS` configure the source exporter without changing shared rules.  The normal defaults
preserve the dbt bundle contract; custom layouts require their own consumer validation.

## Provenance

`upstream.json` in this directory records the three copied Popo fragments, their immutable source
revision, source/adopted hashes and reviewed adaptations.  Root `upstream.json` separately records
adopted editor, Git and GitHub configuration.  The authored `source.mk`, `evidence.mk`,
`dependencies.mk` and `audit.mk` are maintained here through normal code review; they are not
represented as upstream copies.  Policy explicitly lists the copied Make paths, so their checks
remain mandatory.

Format and review copied files before recording adopted hashes.  Preserve their upstream source
hashes and run `make check-upstream-manifests` afterward.  A whitespace edit changes a byte
checksum; no check refreshes hashes automatically.

[configuration reference]: ../docs/CONFIGURATION.md#contributor-command-overrides
