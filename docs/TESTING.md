<!--
TESTING.md
demo-dbt-travel/docs

Copyright © 2026 Dagitali LLC. All rights reserved.

Check selection, test layers and validation evidence boundaries.

Responsibilities
- Map changed interfaces to focused validation commands.
- Distinguish local checks, committed exports and hosted evidence.

Maintainer Notes
- Keep behavior and documentation aligned with canonical project sources.
-->

# Testing

- [Check Selection](#check-selection)
- [Test Layers](#test-layers)
  - [Default Regression Suite](#default-regression-suite)
  - [Source Installation](#source-installation)
  - [Consumer Policy Acceptance](#consumer-policy-acceptance)
- [Python Coverage Reporting](#python-coverage-reporting)
- [Artifact Evidence](#artifact-evidence)
- [Evidence Limits](#evidence-limits)

## Check Selection

| Change | Validation |
| --- | --- |
| Python or contributor configuration | `make lint typecheck test self-check` |
| Dependency declarations | `make dependency-policy`, locked checks and both compatibility selections |
| Header or automation policy | `make file-headers automation-contracts` and `make test TEST_ARGS="-k policy"` |
| Documentation | `make docs-markdown release-records` and verify claims against sources |
| Models or raw/output contract | `make test demo` and affected consumer migration suites |
| Copied configuration | `make check-upstream-manifests` |
| Workflow | `make github-actions-pins automation-contracts actionlint`; install `actionlint` explicitly |
| Export or consumer installation | `make test-installation`; supply `ARTIFACT_DIR` for existing artifacts |
| Inventory tooling | `make sbom-setup sbom` and inspect runtime/tool separation |
| Audit orchestration | `make test TEST_ARGS="-k audit"`; advisory queries remain separate |
| Release | `make check-release RELEASE_VERSION=vMAJOR.MINOR.PATCH` and `make demo` |

Run `make install` explicitly before checks.  `make check` runs the configured quality gate without
syncing or rewriting source.  Hooks delegate to Make through `check-pre-commit` and
`check-pre-push`; the commit-message hook checks Conventional Commits.  No test requires live
services.

`make report-environment` captures the selected interpreter and resolved package versions without
preparing an environment.  Automation fixtures exercise the reusable report from an unrelated
consumer directory, preserve reporting failures and verify that no environment or output is created.

## Test Layers

### Default Regression Suite

Canonical native `[tool.pytest]` settings require pytest 9.1 or newer; the development requirement
is `>=9.1.1,<10`.  `testpaths = ["qa"]` selects the default suite, and `norecursedirs = ["e2e"]`
keeps source-installation tests opt-in.  Explicit test paths still select that suite through Make.
Importlib mode, strict configuration and strict markers follow Popo's shared defaults.

`qa/test_models.py` builds synthetic fixtures in a temporary DuckDB warehouse and checks repeated
execution, upstream deletion and correction reconciliation.  `tests/` contains dbt SQL contract
tests, not Python pytest tests.  `qa/test_export.py` checks deterministic archives, Git identity,
checksums and invalid-reference rejection.  `qa/test_release.py` exercises version mismatch, invalid
release versions and missing release records using isolated fixtures.  `qa/test_release_records.py`
checks historical release records using unrelated project names.  `qa/test_automation.py` executes
setup input validation and PR routing scripts without installing tools or contacting GitHub.  Setup
coverage includes multiline dependency-cache inputs, nested project paths, literal globs, CRLF/blank
lines and rejection of empty cache selections before tool setup.  `qa/test_delivery.py` executes the
actual CD tag-selection shell in disposable Git repositories, covering valid tags, lightweight tags,
invalid versions, development-only commits and commits outside configured release-branch history.
It never publishes or mutates checkout tags.  Audit fixtures reject environment reuse and missing
requirements, dispatch a substitute auditor without installing tools, and retain reports and
failures without querying advisory services.

### Source Installation

`qa/e2e/` is opt-in and excluded from default discovery.  `make test-installation` selects its
source-installation test explicitly; `make test-full` runs both default and installation suites.
`qa/conftest.py` supplies `--artifact-dir` and builds a temporary committed export only when no
artifact directory was supplied.  `make check-release` includes this installation boundary.

### Consumer Policy Acceptance

`qa/test_policy_contracts.py` exercises the public Popo CLI with isolated consumer configuration.
It accepts a fictional project identity and preserved strict data, rejects broken header identity,
purpose and maintenance sections, and validates local action inputs/targets without running their
shell commands.  Successful validation leaves the fixture bytes unchanged.

The release adapter and generic history checker share one implementation of version normalization,
dated records and archive consistency.  Regression tests cover both adapter behavior and standalone
or module entry points.  The PR history checker also runs with site packages disabled, preserving
its standard-library-only setup boundary.  Native boundary-policy fixtures also reject third-party
and adapter imports without executing them; YAML policy fixtures exercise both supported suffixes.

## Python Coverage Reporting

Run `make test-coverage` after explicit `make install`.  This separate target runs the default
regression suite with the locked pytest-cov plugin, prints statement/branch coverage and writes
`reports/coverage.json`.  Coverage data stays under `build/coverage/`.  Both directories are ignored
generated outputs; ordinary `make check` and `make test` remain independent of coverage collection.

The source scope is `scripts/`, configured in `pyproject.toml`; tests and installed dependencies are
excluded from the report.  Subprocess patching measures script execution in child interpreters,
including export and nested test invocations.  The root Make command supplies an absolute source
scope, configuration file and data path so temporary working directories do not change the scope or
receive coverage artifacts.

Override `COVERAGE_DATA_FILE`, `COVERAGE_OUTPUT`, `COVERAGE_COMMAND` or `TEST_ARGS` for another
consumer or a focused run.  Shared rules dispatch the selected command without installing tools.
Test failures still fail the target.  No coverage percentage threshold is imposed.  A focused run is
evidence only for its selected tests and must not be presented as full-suite coverage.

Locked Linux/macOS CI jobs report coverage separately through the same Make interface, following
Popo's branch-coverage convention.  JSON is generated in the runner workspace; no upload or
publication is configured for it.  The percentage describes Python script execution, not SQL model
coverage, all input combinations, hosted enforcement or consumer migrations.  SQL behavior remains
covered by the synthetic warehouse and dbt contract suites.

## Artifact Evidence

Release metadata fixtures accept equivalent Python project-name spellings, including normalized lock
names and unrelated dependencies.  They reject missing or duplicate normalized roots and verify that
validation leaves all metadata and record files unchanged.  These identity checks use the same
normalization convention as Popo's dependency policy.

Exporter fixtures also exercise a separate committed Git checkout with custom repository identity,
package prefix, include paths and output names.  They preserve its dirty working tree, reject
invalid names and selections before writing outputs, and compare default archive bytes with the
original export command.  This validates reuse of the exporter without changing standard consumers.

Exports read committed Git content.  Running export tests against a dirty checkout does not validate
uncommitted SQL or configuration in an archive.  After reviewed integration, export the full commit,
inspect the archive and update consumers with its matching pin; run each consumer's own gates.  No
Python wheel or source distribution is part of this project's installation contract.

Use `make test-installation ARTIFACT_DIR=DIR` to validate the exact selected bundle.  The test
rejects missing artifact directories and checks identity and content before installing the package
into a temporary dbt consumer.  Its warehouse and profile are independent of the checkout.  `make
check-release` builds committed source on demand; it cannot establish uncommitted model changes in
an archive.  CD selects the checked-out tag, exports once and tests that same artifact directory.

## Evidence Limits

For hook-only failures, compare `git diff --cached` with `git diff`: commit hooks hide unstaged
tracked edits, while repository scans can still see untracked files.  Check the named manifest entry
and its copied file in the same snapshot.  A header-classification failure can likewise mean that
the required configuration rule was left unstaged.  See the [contributor staging guidance].

`make dependency-setup DEPENDENCY_BOUNDARY=lowest` and the equivalent `newest` command explicitly
resolve separate environments.  `make test-dependencies` uses an already-prepared selection and
never installs tools.  These tests complement `uv.lock`; they do not replace locked validation.  The
minimum fixture checks direct runtime floors only.  Hosted matrix results, newest selections on
other dates and downstream consumer environments require their own evidence.

Record exact command results, failures and skipped checks.  Local macOS success does not prove
hosted Linux or macOS jobs, tagged delivery, consumer migration or publication.  Manual advisory
audits need network access and are separate from offline regression tests.  Do not weaken policies
to conceal a failure.

[contributor staging guidance]: ../CONTRIBUTING.md#make-and-upstream-configuration
