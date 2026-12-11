# check_release_records.py
# demo-dbt-travel/scripts
#
# Copyright © 2026 Dagitali LLC. All rights reserved.
#
# Project-neutral validation of dated changelogs and release archives.
#
# Responsibilities
# - Require each dated changelog entry to have a matching indexed record.
# - Validate an optional candidate without assuming a project display name.
#
# Maintainer Notes
# - Use only the standard library so PR gates need no project installation.

"""Validate dated release history and indexed version records."""

import argparse
import re
from datetime import date
from pathlib import Path

# SECTION: CONSTANTS


VERSION_PATTERN = r'(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)'
ROOT = Path(__file__).resolve().parents[1]


# !SECTION


# SECTION: FUNCTIONS


def check_records(
    root: Path,
    candidate: str | None = None,
) -> set[str]:
    """
    Validate dated release history and an optional selected candidate.

    Parameters
    ----------
    root : Path
        Checkout containing CHANGELOG.md and docs/releases.
    candidate : str or None, optional
        Required candidate version, optionally prefixed with ``v``.

    Returns
    -------
    set of str
        Normalized release versions present in the dated changelog.

    Raises
    ------
    ValueError
        If versions, dates, records, headings or archive links are invalid.
    OSError, UnicodeError
        If required source files cannot be read as UTF-8 text.
    """
    root = root.resolve()
    if candidate is not None:
        candidate = normalize_version(candidate)
    changelog = (root / 'CHANGELOG.md').read_text(encoding='utf-8')
    entries = re.findall(
        rf'^## \[(v?{VERSION_PATTERN})\] - ([0-9]{{4}}-[0-9]{{2}}-[0-9]{{2}})\s*$',
        changelog,
        re.MULTILINE,
    )
    if not entries:
        raise ValueError('CHANGELOG.md has no dated release sections')
    index = (root / 'docs/releases/README.md').read_text(encoding='utf-8')
    versions: set[str] = set()
    for version, released_on in entries:
        date.fromisoformat(released_on)
        version = version.removeprefix('v')
        if version in versions:
            raise ValueError(f'Duplicate dated changelog section: {version}')
        versions.add(version)
        record = root / 'docs/releases' / f'v{version}.md'
        if not record.resolve().is_relative_to(root) or not record.is_file():
            raise ValueError(f'Missing release document: docs/releases/v{version}.md')
        heading = rf'# .+ v{re.escape(version)}'
        if not any(
            re.fullmatch(heading, line)
            for line in record.read_text(encoding='utf-8').splitlines()
        ):
            raise ValueError(f'Missing version heading in {record.relative_to(root)}')
        if f'(v{version}.md)' not in index:
            raise ValueError(f'Release archive must link v{version}.md')
    if candidate is not None and candidate not in versions:
        raise ValueError(f'CHANGELOG.md has no dated section for {candidate}')
    return versions


def normalize_version(version: str) -> str:
    """
    Normalize an optional version prefix and reject non-release versions.

    Parameters
    ----------
    version : str
        Three-component semantic version, optionally prefixed with ``v``.

    Returns
    -------
    str
        Validated version without its optional prefix.

    Raises
    ------
    ValueError
        If the version does not use the release format.
    """
    normalized = version.removeprefix('v')
    if re.fullmatch(VERSION_PATTERN, normalized) is None:
        raise ValueError('Release version must use [v]MAJOR.MINOR.PATCH')
    return normalized


def main() -> None:
    """
    Validate a checkout and report the release-record result.

    Raises
    ------
    ValueError, OSError, UnicodeError
        If release records are invalid or required inputs cannot be read.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--candidate')
    args = parser.parse_args()
    versions = check_records(args.root, args.candidate)
    print(f'PASS: release records match {len(versions)} dated changelog sections')


# !SECTION


# SECTION: MAIN ENTRY POINT


if __name__ == '__main__':
    main()


# !SECTION
