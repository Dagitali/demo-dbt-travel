# dependencies.mk
# .make
#
# Copyright © 2026 Dagitali LLC. All rights reserved.
#
# Explicit isolated dependency-boundary setup and offline regression checks.
#
# Responsibilities
# - Keep experimental resolutions separate from the locked development environment.
# - Dispatch caller-selected install, verification and test commands.
#
# Maintainer Notes
# - This file is authored here; root variables select project inputs and tools.
# - Setup may use the network; checks never install packages or rewrite a lockfile.

# SECTION: VARIABLES

DEPENDENCY_BOUNDARY ?= newest
DEPENDENCY_ENV_DIR ?= build/dependencies-$(DEPENDENCY_BOUNDARY)
DEPENDENCY_LOWEST_COMMAND ?=
DEPENDENCY_NEWEST_COMMAND ?=
DEPENDENCY_VERIFY_COMMAND ?=
DEPENDENCY_REPORT_COMMAND ?=
DEPENDENCY_CHECK_TARGETS ?= dependency-policy test test-installation

# !SECTION

# SECTION: PHONY TARGETS

##@ Dependency Compatibility

.PHONY: dependency-environment
dependency-environment: ## Validate dependency-boundary selection without setup
	@case "$(DEPENDENCY_BOUNDARY)" in lowest|newest) ;; *) echo "DEPENDENCY_BOUNDARY must be lowest or newest" >&2; exit 2 ;; esac
	@test -n "$(strip $(DEPENDENCY_ENV_DIR))" || (echo "DEPENDENCY_ENV_DIR is required" >&2; exit 2)
	@test "$(abspath $(DEPENDENCY_ENV_DIR))" != "$(abspath $(VENV_DIR))" || (echo "Dependency checks need a separate environment" >&2; exit 2)
	@test -z "$(strip $(VIRTUAL_ENV))" || test "$(abspath $(DEPENDENCY_ENV_DIR))" != "$(abspath $(VIRTUAL_ENV))" || (echo "Dependency checks must not reuse the active environment" >&2; exit 2)

.PHONY: dependency-setup
dependency-setup: dependency-environment ## Install a selected boundary explicitly; network access
	@test -n "$(strip $(if $(filter lowest,$(DEPENDENCY_BOUNDARY)),$(DEPENDENCY_LOWEST_COMMAND),$(DEPENDENCY_NEWEST_COMMAND)))" || (echo "The selected dependency install command is required" >&2; exit 2)
	+$(MAKE) venv VENV_DIR="$(DEPENDENCY_ENV_DIR)"
	$(if $(filter lowest,$(DEPENDENCY_BOUNDARY)),$(DEPENDENCY_LOWEST_COMMAND),$(DEPENDENCY_NEWEST_COMMAND))

.PHONY: test-dependencies
test-dependencies: dependency-environment ## Check an already-prepared dependency environment
	@test -n "$(strip $(DEPENDENCY_PYTHON))" && test -n "$(strip $(DEPENDENCY_VERIFY_COMMAND))" && test -n "$(strip $(DEPENDENCY_REPORT_COMMAND))" && test -n "$(strip $(DEPENDENCY_CHECK_TARGETS))" || (echo "Dependency verification, report and check commands are required" >&2; exit 2)
	$(DEPENDENCY_VERIFY_COMMAND)
	$(DEPENDENCY_REPORT_COMMAND)
	+$(MAKE) $(DEPENDENCY_CHECK_TARGETS) PYTHON='"$(DEPENDENCY_PYTHON)"'

# !SECTION
