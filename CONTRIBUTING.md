<!--
CONTRIBUTING.md
demo-dbt-travel

Copyright © 2026 Dagitali LLC. All rights reserved.

Development workflow, documentation style and release policy.

Responsibilities
- Provide stable contributor commands and review expectations.
- Keep setup, checks, copied configuration and release evidence consistent.

Maintainer Notes
- Keep behavior and documentation aligned with canonical project sources.
-->

# Contributing Guidelines

Contributions to source code, tests, documentation and automation are welcome through issues and
pull requests.  Contributions are distributed under this project's [MIT License].

- [Ways to Contribute](#ways-to-contribute)
- [Development Workflow](#development-workflow)
  - [Development Setup](#development-setup)
- [Protected Branches and PR Routing](#protected-branches-and-pr-routing)
- [Local Quality Gates](#local-quality-gates)
- [Testing](#testing)
- [Source and Documentation Style](#source-and-documentation-style)
- [Make and Upstream Configuration](#make-and-upstream-configuration)
- [Documentation](#documentation)
  - [Documentation Synchronization](#documentation-synchronization)
- [Release Policy](#release-policy)
- [Community Standards](#community-standards)

## Ways to Contribute

Useful contributions include reproducible bug reports, focused proposals, tests for public behavior,
documentation improvements and changes that simplify reuse.  Explain the consumer need, expected
behavior and compatibility effects before undertaking a substantial change.

## Development Workflow

Keep changes focused, include appropriate tests and documentation, and update the [changelog] for
user-visible behavior.  Use the [testing guide] to select checks and the [release policy] for
release-affecting work.

### Development Setup

Use the shared [onboarding procedure] for session planning and review.  This section owns the
checkout-specific setup commands and environment selection.

Install Python 3.13 and uv, then run `make install check demo`.  `make install` syncs `uv.lock`;
ordinary checks do not install tools or rewrite sources.  `make help` lists targets and `make
show-venv` reports environment selection.  `make hooks` separately installs optional commit-message,
commit and push hooks.

Run `make report-environment` after installation to capture the actual selected interpreter version
and installed packages.  This read-only command complements `show-venv` path diagnostics and never
installs tools.  Review diagnostic output before sharing it outside the repository.

## Protected Branches and PR Routing

Use [shared branch protection] and [required-check transitions] for the review baseline and hosted
change procedure.  Local branch routes and declared checks remain authoritative here.

Inspect Git status and preserve unrelated work.  Use feature branches and reviewed pull requests
targeting `develop`; stacked PRs may target an earlier feature branch.  Use Conventional Commits.
Do not merge, tag, publish packages, change visibility or repository rules without explicit
authorization.  Do not stage or commit unrelated work or commit implicitly.

The [workflow map] documents `PR_TARGET_RULES`, release-record checks and exact hosted job
boundaries.  Repository files do not establish that branch protections or required checks are
enabled.  Preserve emitted check names when changing automation and verify hosted enforcement
separately.

## Local Quality Gates

The hygiene hooks follow Popo's shared syntax, byte-order, line-ending, symlink, permalink and
test-name checks.  Test-name checks select `qa/`; `tests/` remains the dbt SQL suite.  Ruff settings
in `pyproject.toml` select Python linting and formatting through Make.

Use `make test-coverage` for a separate Python script coverage report after installing the locked
tools.  Root Make variables select the command and output paths; the shared target does not set a
percentage policy.  Keep source scope in canonical tool configuration and distinguish script
coverage from dbt SQL behavior.  See the [coverage guide].

Native `[tool.pytest]` configuration and the development pytest range live in `pyproject.toml`.
Keep shared runner defaults separate from this repository's `qa/` discovery and explicitly selected
installation suite.  Use the [testing guide] for those boundaries.

## Testing

Use focused tests while iterating and run `make check` before review.  Export or source-delivery
changes also require `make test-installation` against the selected artifact.  The [testing guide]
owns default discovery, separate installation checks, coverage scope and evidence limits.  Keep
fixtures synthetic; consumer migration results belong to their owning repositories.

## Source and Documentation Style

Use single-quoted Python strings, 88-character Python lines, strict typing and NumPy-style public
docstrings.  Ruff uses the preferred quote style inside f-string expressions as well as outer
strings, following Popo's Python 3.13 formatting convention.  Docstring lines fit 79 characters
including indentation.  Describe parameters, returns and propagated exceptions.  Keep tests
synthetic and independent of live services.  Retain the source-checkout contract.

Use Title Case for Markdown headings at every level, preserving product names and code identifiers.
Use file headers with the filename, project identity, copyright, purpose, responsibilities and
maintainer notes.  Use HTML comments in Markdown, hash comments in Python/TOML/YAML/Make and SQL
comments in dbt SQL.  Preserve executable docstrings; do not add comments to JSON, generated
`uv.lock`, `LICENSE`, `NOTICE` or the single-value `.python-version` file.  Keep reference link
definitions together at the bottom of each document and prefer links to canonical guidance.  Sort
definitions lexicographically by destination URL or path exactly as written (case-sensitive), then
by label as a tie-breaker, following Popo.  Preserve destination casing, fragments and encoding.
Reuse Popo's reference labels for equivalent targets where feasible.  Keep table-of-contents anchors
inline; retain inline syntax where a documented machine-readable contract requires it.

`make file-headers` checks filename, directory/project identity, notice, purpose and maintenance
sections with Popo's native templates.  `make automation-contracts` validates workflow YAML, local
action targets, declared inputs and remote action pins.  Both checks belong to the configured
guardrails profile and run through existing hooks and CI without adding an installation step.
Strict data, generated locks, licensing documents and byte-verified frontmatter instructions have
explicit preservation scopes; adding a file format requires a rule or a documented exception.

Keep shared SQL, fixtures, model names and raw/output contracts comparable across downstream
consumers.  Consumers own profiles and orchestration metadata.  Follow [Architecture],
[Design][design guidance] and the [testing guide] when choosing validation.

## Make and Upstream Configuration

Run `make actionlint` after workflow changes with `actionlint` installed explicitly.  This target
uses Popo's public CLI; it does not install tools or run hosted workflows.

Release history is validated by the standard-library-only `scripts/check_release_records.py`.  The
dbt metadata adapter reuses that checker so dated history, headings and archive links share one
implementation.  The PR gate remains usable without installing the project or importing Popo.

Dependency updates must include a regenerated `uv.lock` and pass `make lock-check`.  The local
repository hook performs the same offline consistency check.  Review dependency-update PRs for both
metadata and lock changes; minimum fixtures mirror canonical lower bounds rather than the newest
installed version.  Copied fixture updates also require matching provenance.

`pyproject.toml` owns dependency ranges; `requirements/lowest.txt` mirrors each direct runtime lower
bound for compatibility testing.  Update both together and run `make dependency-policy`.  This
read-only native Popo check is part of the same guardrails profile used by hooks and CI.  `uv.lock`
remains the normal contributor setup contract; compatibility experiments use separate environments
and do not rewrite it.

Mirror Popo's root-variable/include/project-target layout.  Shared rules remain in `.make`; put
`.PHONY` immediately above each phony target.  Keep setup explicit and checks read-only.  Do not
implicitly update copied files.

Use the [intentional-difference register] when comparing Popo updates.  Prefer caller-selected
commands or native policy settings for reusable behavior; preserve the documented runtime,
source-package and consumer boundaries.

`.make/source.mk` contains locally authored configurable source-export and release rules.  The root
selects checkout, repository identity, package paths and output names for the source exporter; keep
default consumer bytes and pin fields compatible when generalizing its interface.
`.make/evidence.mk` separates isolated inventory setup from report generation.
`.make/dependencies.mk` separates compatibility setup from checks of an existing environment.  The
root selects commands and paths; copied Popo fragments retain reviewed, checksum-recorded
adaptations.

`.make/audit.mk` exposes explicit dependency-audit preparation and execution.  `make audit-setup`
exports locked runtime requirements and installs isolated audit tools; `make audit` separately
queries advisory services and retains failing findings.  Neither belongs to ordinary offline checks.
Use [the audit guide] for paths, overrides and evidence limits.

`.make/upstream.json` records shared Make provenance; `upstream.json` records adopted editor, Git
and GitHub configuration.  Preserve the pinned source revision, source hashes, adopted hashes and
reviewed adaptation rationale.  Validate with `make check-upstream-manifests` before accepting
copied updates.

Format and review an adopted file before updating its local `sha256` in the manifest.  Preserve
`upstreamSha256` as the hash of the pinned upstream Git object; formatting alone changes the local
byte checksum.  Recheck provenance and hooks and include the file and manifest together in the
reviewed change.  Checks never refresh hashes automatically or stage files.

Pre-Commit temporarily hides unstaged tracked edits when checking a commit.  A passing working-tree
check therefore does not prove that the staged snapshot is consistent.  Stage each intended copied
file together with its matching manifest entry and any required policy configuration.  Untracked
files can remain visible to repository-wide checks even while tracked edits are hidden.  Use
`git diff --cached` and `git diff` to review both snapshots; partial staging should preserve these
dependencies.  Stage only the files or hunks needed for the intended change.

## Documentation

Describe public behavior and decision-relevant constraints.  Prefer repository-relative reference
links and canonical shared procedures over copied instructions.  Keep public guidance independent of
adjacent checkouts, private notes and generated reports.

### Documentation Synchronization

Use [shared Engineering guidance] for development planning, release preparation, CI incident
diagnosis and required-check transitions.  Keep this project's commands, consumer contracts, branch
routes and publication decisions in local policy; link shared procedures instead of maintaining
duplicate checklists.

Update the README and `Unreleased` changelog for user-visible changes.  Keep [configuration] aligned
with project metadata and model contracts, [testing][testing guide] with Make and pytest, and the
[workflow map] with `.github/`.  Record completed release validation separately from current roadmap
work.  Run `make docs-markdown` and verify factual claims against their canonical sources.

## Release Policy

The [release playbook] owns shared preparation and closeout procedures.  This policy owns source
identity, required validation, consumer compatibility and publication gates.

`pyproject.toml` owns the project version.  Keep `dbt_project.yml` and the root project entry in
`uv.lock` aligned.  This is a source-checkout project with `tool.uv.package = false`; release
preparation does not introduce Python wheels, source distributions or package-registry publication.

Move agreed release changes from `Unreleased` into a dated changelog entry and add a versioned
record to the [release archive].  Follow Popo's record structure:
highlights, scope, compatibility (breaking changes and deprecations), support, validation,
deployment/rollback and limitations.  Write released-form records when requested and preserve
historical evidence.

Run `make install`, `make check-release RELEASE_VERSION=vMAJOR.MINOR.PATCH` and `make demo`.  The
release gate checks aligned metadata, the dated changelog, versioned release record and archive link
alongside ordinary quality checks.  `make release-records` also validates every dated historical
entry, its version heading and its archive link, without assuming a project display name or
comparing old releases to the current package version.  Validate affected consumers before changing
shared contracts.  Export and installation tests read committed content; record dirty-checkout
limitations honestly.  `make check-release` includes disposable consumer installation.
`ARTIFACT_DIR` selects existing source artifacts; an invalid supplied directory is never rebuilt
automatically.  For runtime inventory changes, explicitly run `make sbom-setup sbom` and verify
generator/runtime separation.  CD tests its exported bundle and validates a runtime SBOM before
preparing delivery checksums.

Integrate through reviewed PRs.  Separately authorized annotated tags must match the canonical
version and be reachable from the configured release branch (`main` by default).  CD validates and
exports that commit, retains source artifacts and checksums, and never publishes on a tag push.
Optional GitHub publication requires separately authorized manual opt-in, the repository variable
and a protected release environment.  See the [workflow map][optional publication] for exact gates;
no hosted settings or publication are established by these files.

After integration, update consumer archives and pins together.  Restore a prior reviewed bundle,
matching pin and compatible environment for rollback.  Preserve existing tags and warehouse data.
Version independently from orchestration demos; no fixed deprecation window, stable support period
or backport promise is made.

## Community Standards

Follow the [Code of Conduct] in project spaces.  Use the [support guide] for reproducible help
requests and the [security policy] for sensitive findings; keep private data and credentials out of
public issues and pull requests.

[architecture]: ARCHITECTURE.md
[changelog]: CHANGELOG.md
[workflow map]: CI-CD-WORKFLOWS.md
[the audit guide]: CI-CD-WORKFLOWS.md#dependency-audit
[optional publication]: CI-CD-WORKFLOWS.md#optional-publication
[Code of Conduct]: CODE_OF_CONDUCT.md
[release policy]: CONTRIBUTING.md#release-policy
[design guidance]: DESIGN.md
[intentional-difference register]: DESIGN.md#intentional-differences-from-popo
[MIT License]: LICENSE
[security policy]: SECURITY.md
[support guide]: SUPPORT.md
[configuration]: docs/CONFIGURATION.md
[testing guide]: docs/TESTING.md
[coverage guide]: docs/TESTING.md#python-coverage-reporting
[shared Engineering guidance]: docs/engineering.md
[release archive]: docs/releases/README.md
[onboarding procedure]: https://github.com/Dagitali/engineering/blob/main/development/onboarding.md
[shared branch protection]: https://github.com/Dagitali/engineering/blob/main/governance/branch-protection.md
[release playbook]: https://github.com/Dagitali/engineering/blob/main/playbooks/release.md
[required-check transitions]: https://github.com/Dagitali/engineering/blob/main/runbooks/update-required-checks.md
