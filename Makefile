# Makefile
# demo-dbt-travel
#
# Copyright © 2026 Dagitali LLC. All rights reserved.
#
# Stable contributor interface and project-selected command defaults.
#
# Responsibilities
# - Select reusable Make rules through root variables and includes.
# - Keep package-specific commands separate from generic orchestration.
#
# Maintainer Notes
# - Keep reusable rules in .make and setup separate from checks.

# SECTION: VARIABLES

### Make ###

DEFAULT_TARGET ?= check
CHECK_TARGETS ?= lock-check lint typecheck self-check release-records test
BUILD_TARGETS ?= dist
FORMAT_TARGETS ?= format-python
FORMAT_CHECK_TARGETS ?= format-python-check
LINT_TARGETS ?= lint-python
FIX_TARGETS ?= fix-python
PRE_COMMIT_CHECK_TARGETS ?= lock-check lint self-check release-records
CHECK_RELEASE_TARGETS ?= check docs-markdown release-changelog release-metadata test-installation

### Python and Locked Setup ###

UV ?= uv
PY ?= $(UV) run --no-project python
PYTHON ?= "$(if $(strip $(VIRTUAL_ENV)),$(ACTIVE_ENV_PYTHON),$(VENV_PYTHON))"
MINIMUM_PYTHON_VERSION ?= 3.13
MAXIMUM_PYTHON_VERSION ?= 3.14
MYPY ?= $(PYTHON) -m mypy
DEV_INSTALL_COMMAND ?= UV_PROJECT_ENVIRONMENT="$(VENV_ROOT)" $(UV) sync --locked
LOCK_CHECK_COMMAND ?= $(UV) lock --check --offline
ENVIRONMENT_REPORT_COMMAND ?= $(UV) --no-cache pip list --python $(PYTHON)
COVERAGE_DATA_FILE ?= build/coverage/.coverage
COVERAGE_OUTPUT ?= reports/coverage.json
# Absolute data paths keep subprocess reports out of disposable consumer checkouts.
COVERAGE_COMMAND ?= COVERAGE_FILE="$(if $(or $(filter /%,$(firstword $(COVERAGE_DATA_FILE))),$(findstring :/,$(COVERAGE_DATA_FILE))),$(COVERAGE_DATA_FILE),$(CURDIR)/$(COVERAGE_DATA_FILE))" $(PYTEST) --cov="$(CURDIR)/scripts" --cov-config="$(CURDIR)/pyproject.toml" --cov-report=term-missing --cov-report=json:"$(COVERAGE_OUTPUT)" $(TEST_ARGS)

### Policy and Source Delivery ###

SELF_CHECK_COMMAND ?= $(PROJECT_TOOLS_COMMAND) check-all --profile guardrails
RELEASE_CHANGELOG_COMMAND ?= $(PROJECT_TOOLS_COMMAND) check-release-changelog
ACTIONLINT_COMMAND ?= $(PROJECT_TOOLS_COMMAND) check-actionlint
RELEASE_RECORDS_COMMAND ?= $(PYTHON) scripts/check_release_records.py
SOURCE_ROOT ?= .
SOURCE_REPOSITORY ?= https://github.com/Dagitali/demo-dbt-travel
SOURCE_PREFIX ?= travel_analytics
SOURCE_ARCHIVE_NAME ?= travel-analytics.tar.gz
SOURCE_PIN_NAME ?= dbt-package.json
SOURCE_PATHS ?= LICENSE dbt_project.yml models tests
DIST_BUILD_COMMAND ?= $(PYTHON) scripts/export_package.py --revision "$(SOURCE_REVISION)" --output "$(SOURCE_DIST_DIR)" --root "$(SOURCE_ROOT)" --repository "$(SOURCE_REPOSITORY)" --prefix "$(SOURCE_PREFIX)" --archive-name "$(SOURCE_ARCHIVE_NAME)" --pin-name "$(SOURCE_PIN_NAME)" --paths $(SOURCE_PATHS)

### Runtime Inventory ###

RUNTIME_PYTHON ?= $(RUNTIME_ENV_DIR)/$(if $(filter Windows_NT,$(OS)),Scripts/python.exe,bin/python)
SBOM_PYTHON ?= $(SBOM_ENV_DIR)/$(if $(filter Windows_NT,$(OS)),Scripts/python.exe,bin/python)
RUNTIME_SETUP_COMMAND ?= UV_PROJECT_ENVIRONMENT="$(abspath $(RUNTIME_ENV_DIR))" $(UV) sync --locked --no-dev --no-default-groups
SBOM_SETUP_COMMAND ?= UV_PROJECT_ENVIRONMENT="$(abspath $(SBOM_ENV_DIR))" $(UV) sync --locked --only-group sbom --no-default-groups
SBOM_GENERATE_COMMAND ?= "$(SBOM_PYTHON)" -m cyclonedx_py environment "$(abspath $(RUNTIME_PYTHON))" --output-format JSON --validate --output-file "$(SBOM_OUTPUT)"

### Dependency Compatibility ###

DEPENDENCY_PYTHON ?= $(DEPENDENCY_ENV_DIR)/$(if $(filter Windows_NT,$(OS)),Scripts/python.exe,bin/python)
DEPENDENCY_REQUIREMENTS ?= requirements/lowest.txt
DEPENDENCY_INPUTS ?= --requirements pyproject.toml --group dev
DEPENDENCY_INSTALL_COMMAND ?= $(UV) pip install --python "$(DEPENDENCY_PYTHON)" $(DEPENDENCY_INPUTS) --upgrade
DEPENDENCY_LOWEST_COMMAND ?= $(DEPENDENCY_INSTALL_COMMAND) --constraint "$(DEPENDENCY_REQUIREMENTS)"
DEPENDENCY_NEWEST_COMMAND ?= $(DEPENDENCY_INSTALL_COMMAND)
DEPENDENCY_VERIFY_COMMAND ?= $(UV) --no-cache pip check --python "$(DEPENDENCY_PYTHON)"
DEPENDENCY_REPORT_COMMAND ?= $(UV) --no-cache pip list --python "$(DEPENDENCY_PYTHON)"

### Dependency Audit ###

AUDIT_PYTHON ?= $(AUDIT_ENV_DIR)/$(if $(filter Windows_NT,$(OS)),Scripts/python.exe,bin/python)
AUDIT_EXPORT_COMMAND ?= $(UV) export --locked --no-dev --no-default-groups --no-emit-project --format requirements-txt --output-file "$(AUDIT_REQUIREMENTS)"
AUDIT_SETUP_COMMAND ?= UV_PROJECT_ENVIRONMENT="$(abspath $(AUDIT_ENV_DIR))" $(UV) sync --locked --only-group audit --no-default-groups
AUDIT_RUN_COMMAND ?= "$(AUDIT_PYTHON)" -m pip_audit --requirement "$(AUDIT_REQUIREMENTS)" --no-deps --disable-pip --strict --format json --output "$(AUDIT_FILENAME)"

### Project Commands ###

ARTIFACT_DIR ?=
INSTALLATION_TEST_PATH ?= qa/e2e/test_source_installation.py
INSTALLATION_TEST_ARGS ?= $(TEST_ARGS) $(if $(strip $(ARTIFACT_DIR)),--artifact-dir "$(ARTIFACT_DIR)",)
TEST_ARGS ?=
DEMO_COMMAND ?= $(PYTHON) scripts/demo.py
RELEASE_METADATA_COMMAND ?= $(PYTHON) scripts/check_release.py

include .make/common.mk .make/python.mk .make/policy.mk .make/source.mk .make/evidence.mk .make/dependencies.mk .make/audit.mk

# !SECTION

# SECTION: PHONY TARGETS

##@ Utilities

.PHONY: install
install: dev ## Install the locked tooling environment

##@ Quality

.PHONY: check-pre-push
check-pre-push: check ## Run the local pre-push quality gate

.PHONY: actionlint
actionlint: ## Validate workflows with Popo and an explicitly installed actionlint
	$(ACTIONLINT_COMMAND)

.PHONY: guardrails
guardrails: self-check ## Alias for configured repository policy

.PHONY: release-metadata
release-metadata: ## Check source versions and archive records (RELEASE_VERSION required)
	@test -n "$(strip $(RELEASE_VERSION))" || (echo "RELEASE_VERSION is required" >&2; exit 2)
	$(RELEASE_METADATA_COMMAND) --version "$(RELEASE_VERSION)"

.PHONY: typecheck
typecheck: ## Check Python types using pyproject.toml
	$(MYPY)

##@ Testing

.PHONY: demo
demo: ## Build and verify the synthetic fixture warehouse
	$(DEMO_COMMAND)

.PHONY: test
test: ## Run the default regression suite
	$(PYTEST) $(TEST_ARGS)

.PHONY: test-installation
test-installation: ## Install source artifacts into a disposable local consumer
	$(PYTEST) $(INSTALLATION_TEST_ARGS) "$(INSTALLATION_TEST_PATH)"

.PHONY: test-full
test-full: test test-installation ## Run default and disposable installation suites

# !SECTION
