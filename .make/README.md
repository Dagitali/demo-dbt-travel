<!--
README.md
demo-travel-dbt/.make

Copyright © 2026 Dagitali LLC. All rights reserved.

README guidance and repository responsibilities.

Responsibilities
- README guidance and repository responsibilities.

Maintainer Notes
- Keep behavior and documentation aligned with canonical project sources.
-->

# Make Include Architecture

The root Makefile selects project variables and standalone dbt targets, then
includes common.mk, python.mk and policy.mk. Each phony target has its own
adjacent PHONY declaration. Setup is explicit; ordinary checks never sync.

## Environment Selection

The root selects the active environment when present, otherwise the managed
VENV_DIR interpreter. This selection remains valid when setup creates the
environment during the same Make invocation. The standalone harness invokes
the dbt executable beside that interpreter, rather than relying on global PATH.

## Provenance

upstream.json records the Popo source revision, source/adopted hashes and the
reviewed Python command overrides inherited from the demo conventions. Keep
those fragments and provenance aligned when updating them. Standalone project
commands belong in the root Makefile; package SQL belongs in models and tests.
