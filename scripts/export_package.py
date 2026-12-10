# export_package.py
# demo-travel-dbt/scripts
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
) -> None:
    """
    Export only the reviewed dbt package paths without changing Git state.

    Parameters
    ----------
    revision : str
        Full immutable Git commit available in this checkout.
    output : Path
        Explicit destination for the source bundle and pin metadata.

    Raises
    ------
    ValueError
        If the revision is not a complete immutable commit hash.
    OSError, subprocess.CalledProcessError
        If Git cannot export the tree or outputs cannot be written.
    """
    if not re.fullmatch(r'[0-9a-f]{40}', revision):
        raise ValueError('A full immutable Git commit is required')
    kind = subprocess.check_output(
        ['git', 'cat-file', '-t', revision], cwd=ROOT, text=True
    ).strip()
    if kind != 'commit':
        raise ValueError('The revision must identify a commit, not a tree or tag')
    content = gzip.compress(
        subprocess.check_output(
            [
                'git',
                'archive',
                '--format=tar',
                '--prefix=travel_analytics/',
                revision,
                'LICENSE',
                'dbt_project.yml',
                'models',
                'tests',
            ],
            cwd=ROOT,
        ),
        compresslevel=6,
        mtime=0,
    )
    output.mkdir(parents=True, exist_ok=True)
    (output / 'travel-analytics.tar.gz').write_bytes(content)
    (output / 'dbt-package.json').write_text(
        json.dumps(
            {
                'repository': 'https://github.com/Dagitali/demo-travel-dbt',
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
    args = parser.parse_args()
    export(args.revision, args.output)


# !SECTION


# SECTION: MAIN ENTRY POINT


if __name__ == '__main__':
    main()


# !SECTION
