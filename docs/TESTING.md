<!--
TESTING.md
demo-travel-dbt/docs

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
- [Artifact Evidence](#artifact-evidence)
- [Evidence Limits](#evidence-limits)

## Check Selection

| Change | Validation |
| --- | --- |
| Python or contributor configuration | `make lint typecheck test self-check` |
| Documentation | `make docs-markdown release-records` and verify claims against sources |
| Models or raw/output contract | `make test demo` and affected consumer migration suites |
| Copied configuration | `make check-upstream-manifests` |
| Workflow | `make github-actions-pins self-check` and `actionlint` when available |
| Release | `make check-release RELEASE_VERSION=vMAJOR.MINOR.PATCH` and `make demo` |

Run `make install` explicitly before checks.  `make check` runs the configured quality gate without
syncing or rewriting source.  Hooks delegate to Make through `check-pre-commit` and
`check-pre-push`; the commit-message hook checks Conventional Commits.  No test requires live
services.

## Test Layers

`qa/test_models.py` builds synthetic fixtures in a temporary DuckDB warehouse and checks repeated
execution, upstream deletion and correction reconciliation.  `tests/` contains dbt SQL contract
tests, not Python pytest tests.  `qa/test_export.py` checks deterministic archives, Git identity,
checksums and invalid-reference rejection.  `qa/test_release.py` exercises version mismatch, invalid
release versions and missing release records using isolated fixtures.  `qa/test_release_records.py`
checks historical release records using unrelated project names.  `qa/test_automation.py` executes
setup input validation and PR routing scripts without installing tools or contacting GitHub.
`qa/test_delivery.py` executes the actual CD tag-selection shell in disposable Git repositories,
covering valid tags, lightweight tags, invalid versions and commits outside default-branch history.
It never publishes or mutates checkout tags.

## Artifact Evidence

Exports read committed Git content.  Running export tests against a dirty checkout does not validate
uncommitted SQL or configuration in an archive.  After reviewed integration, export the full commit,
inspect the archive and update consumers with its matching pin; run each consumer's own gates.  No
Python wheel or source distribution is part of this project's installation contract.

## Evidence Limits

Record exact command results, failures and skipped checks.  Local macOS success does not prove
hosted Linux or macOS jobs, tagged delivery, consumer migration or publication.  Manual advisory
audits need network access and are separate from offline regression tests.  Do not weaken policies
to conceal a failure.
