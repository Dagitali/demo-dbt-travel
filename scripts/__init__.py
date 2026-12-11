# __init__.py
# demo-dbt-travel/scripts
#
# Copyright © 2026 Dagitali LLC. All rights reserved.
#
# Importable checkout tools with explicit command-line entry points.
#
# Responsibilities
# - Allow checkout scripts to share read-only validation helpers.
# - Keep imports free of command execution.
#
# Maintainer Notes
# - Preserve standalone script and module entry points.
# - Keep project tooling separate from the delivered dbt package.


"""Share checkout tooling without running command-line entry points."""
