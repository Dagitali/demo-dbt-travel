# Makefile
# demo-travel-dbt
#
# Copyright © 2026 Dagitali LLC. All rights reserved.
#
# Stable contributor setup, quality and release entry points.
#
# Responsibilities
# - Stable contributor setup, quality and release entry points.
#
# Maintainer Notes
# - Keep reusable rules in .make and setup separate from checks.

# Shared dbt package: explicit setup and read-only quality gates.
DEFAULT_TARGET ?= check
PRE_COMMIT_CHECK_TARGETS ?= lint self-check
RELEASE_VERSION ?=
CHECK_TARGETS ?= lock-check lint typecheck self-check test
FORMAT_TARGETS ?= format-python
FORMAT_CHECK_TARGETS ?= format-python-check
LINT_TARGETS ?= lint-python
FIX_TARGETS ?= fix-python
SELF_CHECK_COMMAND ?= $(PROJECT_TOOLS_COMMAND) check-all --profile guardrails
DEV_INSTALL_COMMAND ?= UV_PROJECT_ENVIRONMENT="$(VENV_ROOT)" uv sync --locked
PYTHON ?= "$(if $(strip $(VIRTUAL_ENV)),$(ACTIVE_ENV_PYTHON),$(VENV_PYTHON))"
PY ?= uv run --no-project --python 3.13 python
MINIMUM_PYTHON_VERSION ?= 3.13
MAXIMUM_PYTHON_VERSION ?= 3.14

include .make/common.mk .make/python.mk .make/policy.mk

.PHONY: install
install: dev ## Install the locked tooling environment

.PHONY: lock-check
lock-check: ## Reject stale dependency locks
	uv lock --check --offline

.PHONY: typecheck
typecheck: ## Check standalone demo types
	$(PYTHON) -m mypy

.PHONY: test
test: ## Exercise standalone models and correction/replay contracts
	$(PYTHON) -m pytest

.PHONY: demo
demo: ## Build both synthetic fixture days
	$(PYTHON) scripts/demo.py

.PHONY: guardrails
guardrails: ## Run repository policy
	$(SELF_CHECK_COMMAND)

.PHONY: release-changelog
release-changelog: ## Verify a dated release entry (RELEASE_VERSION=vMAJOR.MINOR.PATCH)
	@test -n "$(strip $(RELEASE_VERSION))" || \
		(echo "RELEASE_VERSION is required" >&2; exit 2)
	$(PROJECT_TOOLS_COMMAND) check-release-changelog "$(RELEASE_VERSION)"

.PHONY: check-release
check-release: check docs-markdown release-changelog release-metadata ## Validate source and release records

.PHONY: release-metadata
release-metadata: ## Check source versions and archive records (RELEASE_VERSION required)
	@test -n "$(strip $(RELEASE_VERSION))" || \
		(echo "RELEASE_VERSION is required" >&2; exit 2)
	$(PYTHON) scripts/check_release.py --version "$(RELEASE_VERSION)"

.PHONY: check-pre-push
check-pre-push: check ## Run the local pre-push quality gate
