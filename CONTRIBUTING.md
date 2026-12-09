# Contributing

Use feature branches into develop, Python 3.13, single quotes, 88-character
Python lines, NumPy public docstrings and Title Case Markdown headings.
Run `make install check demo`. Preserve model/schema names and validate consumer
migration tests before changing the raw/output contract. Version the package
independently from the orchestration demos. Keep copied Make provenance intact.

- [Release Policy](#release-policy)

## Release Policy

`pyproject.toml` owns the project version. Keep `dbt_project.yml` and the root
project entry in `uv.lock` aligned. This is a source-checkout project with
`tool.uv.package = false`; release preparation does not introduce a Python wheel,
source distribution or package-registry publication.

Move release changes from `Unreleased` into a dated changelog entry and add a
versioned record to the [release archive](docs/releases/README.md). Follow Popo's
release-record structure: scope, compatibility, support, validation, rollback
and limitations. Use Title Case for all Markdown headings, preserving product
names and code identifiers. Write released-form records when requested while
keeping local results distinct from tag, hosted CI and publication evidence.

Run `make install`, `make check-release RELEASE_VERSION=v0.0.0` and `make demo`
for this initial release. For subsequent versions, supply the intended version.
Verify the project and dbt versions agree, and test consumer migration gates
before changing their shared SQL or data contracts. The standalone tests export
committed Git content; they do not prove that uncommitted changes are present in
a release archive.

Integrate through a reviewed feature PR targeting `develop`. Tagging and
publication require separate explicit authorization. After integration, export
from the full reviewed release commit using the README procedure and update
consumer archives and pins together. Preserve existing tags and previously
reviewed bundles for rollback. CI currently validates source; it does not create
GitHub Releases or publish packages.
