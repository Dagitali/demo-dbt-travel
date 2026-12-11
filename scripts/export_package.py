# export_package.py
# demo-dbt-travel/scripts
#
# Copyright © 2026 Dagitali LLC. All rights reserved.
#
# Deterministic dbt source export from immutable Git commits.
#
# Responsibilities
# - Export the selected package paths with stable compression.
# - Record source identity and a SHA-256 content checksum.
#
# Maintainer Notes
# - Do not fetch, tag or publish; export only committed package paths.

"""Export deterministic dbt source bundles pinned to immutable commits."""

import argparse
import gzip
import hashlib
import json
import re
import subprocess
from pathlib import Path

# SECTION: CONSTANTS


ROOT = Path(__file__).resolve().parents[1]


# !SECTION


# SECTION: FUNCTIONS


def export(
    revision: str,
    output: Path,
    *,
    root: Path = ROOT,
    repository: str = 'https://github.com/Dagitali/demo-dbt-travel',
    prefix: str = 'travel_analytics',
    archive_name: str = 'travel-analytics.tar.gz',
    pin_name: str = 'dbt-package.json',
    paths: tuple[str, ...] = ('LICENSE', 'dbt_project.yml', 'models', 'tests'),
) -> None:
    """
    Export only the reviewed dbt package paths without changing Git state.

    Parameters
    ----------
    revision : str
        Full immutable Git commit available in this checkout.
    output : Path
        Explicit destination for the source bundle and pin metadata.
    root : Path, optional
        Git source checkout; defaults to the checkout containing this script.
    repository : str, optional
        Repository identity recorded in the pin; no remote is contacted.
    prefix : str, optional
        Single directory name containing the archived package.
    archive_name : str, optional
        Basename of the gzip-compressed tar output.
    pin_name : str, optional
        Basename of the JSON pin output, distinct from the archive name.
    paths : tuple of str, optional
        Literal root-relative Git paths to include, in archive selection order.

    Raises
    ------
    ValueError
        If the revision, output names or source path selection is invalid.
    OSError, subprocess.CalledProcessError
        If Git cannot export the tree or outputs cannot be written.
    """
    if not re.fullmatch(r'[0-9a-f]{40}', revision):
        raise ValueError('A full immutable Git commit is required')
    if not repository.strip():
        raise ValueError('A repository identity is required')
    for label, name in (
        ('prefix', prefix),
        ('archive name', archive_name),
        ('pin name', pin_name),
    ):
        if not re.fullmatch(r'[A-Za-z0-9_][A-Za-z0-9_.-]*', name):
            raise ValueError(f'The {label} must be a single safe path component')
    if archive_name.casefold() == pin_name.casefold():
        raise ValueError('Archive and pin names must be distinct')
    if not paths or any(
        not path
        or '\\' in path
        or ':' in path
        or any(part in ('', '.', '..') for part in path.split('/'))
        for path in paths
    ):
        raise ValueError('Source paths must be explicit root-relative Git paths')
    kind = subprocess.check_output(
        ['git', 'cat-file', '-t', revision], cwd=root, text=True
    ).strip()
    if kind != 'commit':
        raise ValueError('The revision must identify a commit, not a tree or tag')
    content = gzip.compress(
        subprocess.check_output(
            [
                'git',
                '--literal-pathspecs',
                'archive',
                '--format=tar',
                f'--prefix={prefix}/',
                revision,
                '--',
                *paths,
            ],
            cwd=root,
        ),
        compresslevel=6,
        mtime=0,
    )
    output.mkdir(parents=True, exist_ok=True)
    (output / archive_name).write_bytes(content)
    (output / pin_name).write_text(
        json.dumps(
            {
                'repository': repository,
                'revision': revision,
                'sha256': hashlib.sha256(content).hexdigest(),
            },
            indent=2,
        )
        + '\n'
    )


def main() -> None:
    """Export a review artifact into an explicitly selected directory."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--revision', required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument(
        '--repository', default='https://github.com/Dagitali/demo-dbt-travel'
    )
    parser.add_argument('--prefix', default='travel_analytics')
    parser.add_argument('--archive-name', default='travel-analytics.tar.gz')
    parser.add_argument('--pin-name', default='dbt-package.json')
    parser.add_argument(
        '--paths', nargs='+', default=['LICENSE', 'dbt_project.yml', 'models', 'tests']
    )
    args = parser.parse_args()
    export(
        args.revision,
        args.output,
        root=args.root,
        repository=args.repository,
        prefix=args.prefix,
        archive_name=args.archive_name,
        pin_name=args.pin_name,
        paths=tuple(args.paths),
    )


# !SECTION


# SECTION: MAIN ENTRY POINT


if __name__ == '__main__':
    main()


# !SECTION
