# check_release.py
# demo-dbt-travel/scripts
#
# Copyright © 2026 Dagitali LLC. All rights reserved.
#
# Read-only source-release identity and archive validation.
#
# Responsibilities
# - Compare canonical, dbt and locked versions to a selected release.
# - Require a versioned record and matching archive link.
#
# Maintainer Notes
# - Treat pyproject.toml as canonical and keep validation offline.
# - Normalize Python project identity while preserving explicit dbt identifiers.
#
# References
# - Python project name normalization:
#   https://packaging.python.org/en/latest/specifications/name-normalization/

"""Validate source versions and release records without changing files."""

import argparse
import re
import tomllib
from pathlib import Path
from typing import TYPE_CHECKING

import yaml

if TYPE_CHECKING or __package__:
    from .check_release_records import check_records, normalize_version
else:
    from check_release_records import check_records, normalize_version

# SECTION: CONSTANTS


ROOT = Path(__file__).resolve().parents[1]


# !SECTION


# SECTION: FUNCTIONS


def check_release(
    root: Path,
    version: str,
) -> None:
    """
    Check canonical, dbt and locked versions against a selected release.

    Parameters
    ----------
    root : Path
        Source checkout containing project metadata and release records.
    version : str
        Semantic release version, optionally prefixed with ``v``.

    Raises
    ------
    ValueError
        If the version, metadata alignment or release record is invalid.
    OSError, tomllib.TOMLDecodeError, yaml.YAMLError
        If required inputs cannot be read or parsed.
    """
    expected = normalize_version(version)
    project = tomllib.loads((root / 'pyproject.toml').read_text())['project']
    dbt = yaml.safe_load((root / 'dbt_project.yml').read_text())
    lock = tomllib.loads((root / 'uv.lock').read_text())
    canonical_name = re.sub(r'[-_.]+', '-', project['name']).lower()
    locked = [
        package
        for package in lock['package']
        if re.sub(r'[-_.]+', '-', package['name']).lower() == canonical_name
    ]
    if len(locked) != 1:
        raise ValueError(
            'The lockfile must contain exactly one package matching '
            'the normalized project name'
        )
    if (
        project['version'] != expected
        or dbt['version'] != expected
        or locked[0]['version'] != expected
    ):
        raise ValueError('Project, dbt and locked root versions must match the release')
    check_records(root, expected)


def main() -> None:
    """
    Validate the selected release and report success.

    Raises
    ------
    ValueError, OSError, tomllib.TOMLDecodeError, yaml.YAMLError
        If metadata or release-record validation fails.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--version', required=True)
    parser.add_argument('--root', type=Path, default=ROOT)
    args = parser.parse_args()
    check_release(args.root, args.version)
    print(f'PASS: source versions and release records match {args.version}')


# !SECTION


# SECTION: MAIN ENTRY POINT


if __name__ == '__main__':
    main()


# !SECTION
