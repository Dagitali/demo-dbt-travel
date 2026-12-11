# evidence.mk
# .make
#
# Copyright © 2026 Dagitali LLC. All rights reserved.
#
# Explicit isolated-environment setup and configurable inventory generation.
#
# Responsibilities
# - Keep inventory tooling separate from the environment being inspected.
# - Expose setup separately from report generation and ordinary source checks.
#
# Maintainer Notes
# - This file is authored here; project commands belong in the root Makefile.
# - Reuse the guarded venv target and never delete existing environments.

# SECTION: VARIABLES

RUNTIME_ENV_DIR ?= build/runtime
SBOM_ENV_DIR ?= build/sbom-tools
SBOM_OUTPUT ?= reports/python-sbom.json
RUNTIME_SETUP_COMMAND ?=
SBOM_SETUP_COMMAND ?=
SBOM_GENERATE_COMMAND ?=

# !SECTION

# SECTION: PHONY TARGETS

##@ Inventory

.PHONY: sbom
sbom: ## Generate and validate an inventory with already-prepared tools
	@test -n "$(strip $(SBOM_GENERATE_COMMAND))" && test -n "$(strip $(SBOM_OUTPUT))" || (echo "SBOM_GENERATE_COMMAND and SBOM_OUTPUT are required" >&2; exit 2)
	mkdir -p "$(dir $(SBOM_OUTPUT))"
	$(SBOM_GENERATE_COMMAND)

.PHONY: sbom-setup
sbom-setup: ## Prepare isolated runtime and inventory tools explicitly
	@test -n "$(strip $(RUNTIME_ENV_DIR))" && test -n "$(strip $(SBOM_ENV_DIR))" || (echo "Runtime and SBOM environment directories are required" >&2; exit 2)
	@test -n "$(strip $(RUNTIME_SETUP_COMMAND))" && test -n "$(strip $(SBOM_SETUP_COMMAND))" || (echo "Runtime and SBOM setup commands are required" >&2; exit 2)
	@test "$(abspath $(RUNTIME_ENV_DIR))" != "$(abspath $(SBOM_ENV_DIR))" && test "$(abspath $(RUNTIME_ENV_DIR))" != "$(abspath $(VENV_DIR))" && test "$(abspath $(SBOM_ENV_DIR))" != "$(abspath $(VENV_DIR))" || (echo "Runtime, SBOM tools and development environments must be distinct" >&2; exit 2)
	@test -z "$(strip $(VIRTUAL_ENV))" || { test "$(abspath $(RUNTIME_ENV_DIR))" != "$(abspath $(VIRTUAL_ENV))" && test "$(abspath $(SBOM_ENV_DIR))" != "$(abspath $(VIRTUAL_ENV))"; } || (echo "Inventory environments must not reuse the active environment" >&2; exit 2)
	+$(MAKE) venv VENV_DIR="$(RUNTIME_ENV_DIR)"
	$(RUNTIME_SETUP_COMMAND)
	+$(MAKE) venv VENV_DIR="$(SBOM_ENV_DIR)"
	$(SBOM_SETUP_COMMAND)

# !SECTION
