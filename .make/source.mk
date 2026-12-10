# source.mk
# .make
#
# Copyright © 2026 Dagitali LLC. All rights reserved.
#
# Configurable source validation, export and release orchestration.
#
# Responsibilities
# - Run caller-selected lock, export and release-record commands.
# - Keep source checks independent of setup, publication and output deletion.
#
# Maintainer Notes
# - This file is authored here; copied Popo fragments have separate provenance.
# - Select project commands in the root Makefile before including this file.

# SECTION: VARIABLES

LOCK_CHECK_COMMAND ?=
DIST_BUILD_COMMAND ?=
RELEASE_CHANGELOG_COMMAND ?=
RELEASE_RECORDS_COMMAND ?=
CHECK_RELEASE_TARGETS ?= check docs-markdown release-changelog release-records
RELEASE_VERSION ?=
SOURCE_REVISION ?=
SOURCE_DIST_DIR ?= dist

# !SECTION

# SECTION: PHONY TARGETS

##@ Quality

.PHONY: check-release
check-release: $(CHECK_RELEASE_TARGETS) ## Run configured source and release gates
	@test -n "$(strip $(CHECK_RELEASE_TARGETS))" || (echo "CHECK_RELEASE_TARGETS must select release checks" >&2; exit 2)

.PHONY: lock-check
lock-check: ## Validate dependency lock consistency without setup
	@test -n "$(strip $(LOCK_CHECK_COMMAND))" || (echo "LOCK_CHECK_COMMAND is required" >&2; exit 2)
	$(LOCK_CHECK_COMMAND)

.PHONY: release-changelog
release-changelog: ## Validate a dated entry (RELEASE_VERSION=vMAJOR.MINOR.PATCH)
	@test -n "$(strip $(RELEASE_VERSION))" || (echo "RELEASE_VERSION is required" >&2; exit 2)
	@test -n "$(strip $(RELEASE_CHANGELOG_COMMAND))" || (echo "RELEASE_CHANGELOG_COMMAND is required" >&2; exit 2)
	$(RELEASE_CHANGELOG_COMMAND) "$(RELEASE_VERSION)"

.PHONY: release-records
release-records: ## Validate historical release records and their archive
	@test -n "$(strip $(RELEASE_RECORDS_COMMAND))" || (echo "RELEASE_RECORDS_COMMAND is required" >&2; exit 2)
	$(RELEASE_RECORDS_COMMAND)

##@ Packaging

.PHONY: dist
dist: ## Export an immutable source revision into an explicit output directory
	@test -n "$(strip $(SOURCE_REVISION))" || (echo "SOURCE_REVISION is required" >&2; exit 2)
	@test -n "$(strip $(SOURCE_DIST_DIR))" || (echo "SOURCE_DIST_DIR is required" >&2; exit 2)
	@test -n "$(strip $(DIST_BUILD_COMMAND))" || (echo "DIST_BUILD_COMMAND is required" >&2; exit 2)
	$(DIST_BUILD_COMMAND)

# !SECTION
