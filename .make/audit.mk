# audit.mk
# .make
#
# Copyright © 2026 Dagitali LLC. All rights reserved.
#
# Explicit isolated audit setup and caller-selected advisory checks.
#
# Responsibilities
# - Separate requirements export and tool installation from audit execution.
# - Preserve audit failures and keep ordinary checks independent of services.
#
# Maintainer Notes
# - This file is authored here; the root selects tools and command arguments.
# - Never apply fixes, publish reports or reuse the contributor environment.

# SECTION: VARIABLES

AUDIT_ENV_DIR ?= build/audit-tools
AUDIT_REQUIREMENTS ?= build/audit/runtime-requirements.txt
AUDIT_FILENAME ?= reports/audit.json
AUDIT_EXPORT_COMMAND ?=
AUDIT_SETUP_COMMAND ?=
AUDIT_RUN_COMMAND ?=

# !SECTION

# SECTION: PHONY TARGETS

##@ Dependency Audit

.PHONY: audit
audit: audit-environment ## Query advisories with prepared tools; never install or fix
	@$(if $(strip $(AUDIT_RUN_COMMAND)),:,echo "AUDIT_RUN_COMMAND is required" >&2; exit 2)
	@test -f "$(AUDIT_REQUIREMENTS)" || (echo "Audit requirements are missing; run audit-setup explicitly" >&2; exit 2)
	mkdir -p "$(dir $(AUDIT_FILENAME))"
	$(AUDIT_RUN_COMMAND)

.PHONY: audit-environment
audit-environment: ## Validate isolated audit paths without setup or network access
	@test -n "$(strip $(AUDIT_ENV_DIR))" && test -n "$(strip $(AUDIT_REQUIREMENTS))" && test -n "$(strip $(AUDIT_FILENAME))" || (echo "Audit environment, requirements and report paths are required" >&2; exit 2)
	@test "$(abspath $(AUDIT_ENV_DIR))" != "$(abspath $(VENV_DIR))" || (echo "Audit tools must not reuse the development environment" >&2; exit 2)
	@test -z "$(strip $(VIRTUAL_ENV))" || test "$(abspath $(AUDIT_ENV_DIR))" != "$(abspath $(VIRTUAL_ENV))" || (echo "Audit tools must not reuse the active environment" >&2; exit 2)

.PHONY: audit-setup
audit-setup: audit-environment ## Export runtime requirements and install tools explicitly
	@$(if $(and $(strip $(AUDIT_EXPORT_COMMAND)),$(strip $(AUDIT_SETUP_COMMAND))),:,echo "Audit export and setup commands are required" >&2; exit 2)
	+$(MAKE) venv VENV_DIR="$(AUDIT_ENV_DIR)"
	mkdir -p "$(dir $(AUDIT_REQUIREMENTS))"
	$(AUDIT_EXPORT_COMMAND)
	$(AUDIT_SETUP_COMMAND)

# !SECTION
