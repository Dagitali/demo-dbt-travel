# test_release_records.py
# demo-dbt-travel/qa
#
# Copyright © 2026 Dagitali LLC. All rights reserved.
#
# Offline coverage for project-neutral historical release-record validation.
#
# Responsibilities
# - Reject inconsistent history, candidate versions and escaped record paths.
#
# Maintainer Notes
# - Use unrelated fictional project names to keep the validator reusable.

"""Exercise historical release records using disposable source trees."""

import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest

# SECTION: CONSTANTS


SCRIPT = Path(__file__).resolve().parents[1] / 'scripts/check_release_records.py'
SPEC = importlib.util.spec_from_file_location('check_release_records', SCRIPT)
assert SPEC and SPEC.loader
RECORDS = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(RECORDS)


# !SECTION


# SECTION: FIXTURES


@pytest.fixture(name='history')
def history_fixture(
    tmp_path: Path,
) -> Path:
    """Create dated records for a fictional project with multiple releases."""
    (tmp_path / 'CHANGELOG.md').write_text(
        '# Changelog\n\n## Unreleased\n\n'
        '## [1.2.0] - 2026-12-10\n\n## [v1.1.0] - 2026-12-09\n'
    )
    records = tmp_path / 'docs/releases'
    records.mkdir(parents=True)
    (records / 'README.md').write_text('[latest](v1.2.0.md)\n[previous](v1.1.0.md)\n')
    for version in ('1.2.0', '1.1.0'):
        (records / f'v{version}.md').write_text(f'# Example Source v{version}\n')
    return tmp_path


# !SECTION


# SECTION: TESTS


def test_records_accept_unrelated_project_and_historical_versions(
    history: Path,
) -> None:
    """
    Validate all dated entries without comparing them to a current version.
    """
    assert RECORDS.check_records(history, 'v1.2.0') == {'1.2.0', '1.1.0'}


def test_records_cli_needs_only_the_standard_library(history: Path) -> None:
    """Keep the setup-only PR gate independent of Popo and project installs."""
    result = subprocess.run(
        [
            sys.executable,
            '-S',
            str(SCRIPT),
            '--root',
            str(history),
            '--candidate',
            'v1.2.0',
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr


@pytest.mark.parametrize(
    'candidate',
    ['../1.2.0', 'v01.2.0', '1.2.0rc1', '2.0.0'],
)
def test_records_reject_invalid_or_missing_candidate(
    history: Path, candidate: str
) -> None:
    """Reject malformed candidates and valid versions absent from history."""
    with pytest.raises(ValueError):
        RECORDS.check_records(history, candidate)


@pytest.mark.parametrize(
    ('filename', 'content', 'message'),
    [
        ('CHANGELOG.md', '## Unreleased\n', 'no dated release'),
        ('CHANGELOG.md', '## [1.2.0] - 2026-02-30\n', 'day'),
        (
            'CHANGELOG.md',
            '## [1.2.0] - 2026-12-10\n\n## [v1.2.0] - 2026-12-10\n',
            'Duplicate',
        ),
        ('docs/releases/v1.2.0.md', '# Example Source v9.0.0\n', 'version heading'),
        ('docs/releases/README.md', '# Empty Archive\n', 'must link'),
    ],
)
def test_records_reject_inconsistent_history(
    history: Path,
    filename: str,
    content: str,
    message: str,
) -> None:
    """Reject malformed dates and inconsistent record identities or links."""
    (history / filename).write_text(content)
    with pytest.raises(ValueError, match=message):
        RECORDS.check_records(history)


def test_records_reject_missing_or_external_document(
    history: Path,
    tmp_path: Path,
) -> None:
    """Keep versioned records inside the selected source tree."""
    record = history / 'docs/releases/v1.2.0.md'
    record.unlink()
    with pytest.raises(ValueError, match='Missing release document'):
        RECORDS.check_records(history)
    external = tmp_path.parent / f'{tmp_path.name}-external.md'
    external.write_text('# Example Source v1.2.0\n')
    try:
        record.symlink_to(external)
        with pytest.raises(ValueError, match='Missing release document'):
            RECORDS.check_records(history)
    finally:
        external.unlink()


# !SECTION
