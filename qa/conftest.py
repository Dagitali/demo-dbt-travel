# conftest.py
# demo-travel-dbt/qa
#
# Copyright © 2026 Dagitali LLC. All rights reserved.
#
# Shared options and source artifacts for opt-in installation tests.
#
# Responsibilities
# - Accept prebuilt source artifacts or export committed HEAD on demand.
# - Keep default tests independent of artifact creation and live services.
#
# Maintainer Notes
# - A supplied artifact directory must be used as-is; never silently rebuild
#   it.

"""Provide source artifacts to tests that explicitly request them."""

import subprocess
import sys
from pathlib import Path

import pytest

# SECTION: CONSTANTS


ROOT = Path(__file__).resolve().parents[1]


# ! SECTION


# SECTION: FUNCTIONS


def pytest_addoption(
    parser: pytest.Parser,
) -> None:
    """Register an optional directory of already-built source artifacts."""
    parser.addoption(
        '--artifact-dir',
        type=Path,
        help='Validate these source artifacts instead of exporting committed HEAD',
    )


# ! SECTION


# SECTION: FIXTURES


@pytest.fixture(name='source_artifacts', scope='session')
def source_artifacts_fixture(
    request: pytest.FixtureRequest,
    tmp_path_factory: pytest.TempPathFactory,
) -> Path:
    """
    Use supplied artifacts or export HEAD into an isolated temporary directory.
    """
    selected = request.config.getoption('artifact_dir')
    if selected is not None:
        output = Path(selected).resolve()
        if not output.is_dir():
            raise pytest.UsageError(f'Artifact directory does not exist: {output}')
        return output
    output = tmp_path_factory.mktemp('source-artifacts')
    revision = subprocess.check_output(
        ['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True
    ).strip()
    subprocess.run(
        [
            sys.executable,
            str(ROOT / 'scripts/export_package.py'),
            '--revision',
            revision,
            '--output',
            str(output),
        ],
        check=True,
    )
    return output
