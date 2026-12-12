# test_release.py
# demo-dbt-travel/qa
#
# Copyright © 2026 Dagitali LLC. All rights reserved.
#
# Offline regression coverage for source-release metadata.
#
# Responsibilities
# - Exercise aligned metadata using fictional project identities.
# - Reject version drift, invalid releases and missing records.
#
# Maintainer Notes
# - Keep behavior and documentation aligned with canonical project sources.

"""
Exercise release metadata failures using isolated offline source fixtures.
"""

import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest

# SECTION: CONSTANTS


SCRIPT = Path(__file__).resolve().parents[1] / 'scripts/check_release.py'
SPEC = importlib.util.spec_from_file_location('scripts.check_release', SCRIPT)
assert SPEC and SPEC.loader
RELEASE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(RELEASE)


# !SECTION


# SECTION: FIXTURES


@pytest.fixture(name='checkout')
def checkout_fixture(
    tmp_path: Path,
) -> Path:
    """Create an isolated checkout with matching release metadata."""
    (tmp_path / 'pyproject.toml').write_text(
        '[project]\nname = "example-source"\nversion = "0.0.0"\n'
    )
    (tmp_path / 'dbt_project.yml').write_text("version: '0.0.0'\n")
    (tmp_path / 'uv.lock').write_text(
        '[[package]]\nname = "example-source"\nversion = "0.0.0"\n'
    )
    (tmp_path / 'CHANGELOG.md').write_text('## [0.0.0] - 2026-12-11\n')
    records = tmp_path / 'docs/releases'
    records.mkdir(parents=True)
    (records / 'v0.0.0.md').write_text('# Example Source v0.0.0\n')
    (records / 'README.md').write_text('[v0.0.0](v0.0.0.md)\n')
    return tmp_path


# !SECTION


# SECTION: TESTS


@pytest.mark.parametrize(
    ('project_name', 'locked_name'),
    [
        ('Example_Source', 'example-source'),
        ('example.source', 'EXAMPLE-SOURCE'),
        ('Example-._Source', 'example-source'),
        ('example-source', 'example_source'),
    ],
)
def test_release_accepts_equivalent_project_names_without_rewriting(
    checkout: Path,
    project_name: str,
    locked_name: str,
) -> None:
    """
    Accept standard name equivalents and preserve the consumer's metadata.
    """
    project = checkout / 'pyproject.toml'
    project.write_text(project.read_text().replace('example-source', project_name))
    lock = checkout / 'uv.lock'
    lock.write_text(lock.read_text().replace('example-source', locked_name))
    lock.write_text(
        lock.read_text()
        + '\n[[package]]\nname = "unrelated-dependency"\nversion = "1.2.3"\n'
    )
    before = {path: path.read_bytes() for path in checkout.rglob('*') if path.is_file()}
    RELEASE.check_release(checkout, 'v0.0.0')
    assert {
        path: path.read_bytes() for path in checkout.rglob('*') if path.is_file()
    } == before


@pytest.mark.parametrize(
    'version',
    ['0.0.0', 'v0.0.0'],
)
def test_release_accepts_matching_source_versions(
    checkout: Path,
    version: str,
) -> None:
    """Accept matching source versions with or without a `v` prefix."""
    RELEASE.check_release(checkout, version)


@pytest.mark.parametrize(
    ('filename', 'content', 'message'),
    [
        ('CHANGELOG.md', '## [0.0.0] - 2026-02-30\n', 'day'),
        (
            'CHANGELOG.md',
            '## [0.0.0] - 2026-12-11\n## [v0.0.0] - 2026-12-11\n',
            'Duplicate',
        ),
        ('docs/releases/v0.0.0.md', '# Example Source v9.0.0\n', 'version heading'),
    ],
)
def test_release_adapter_enforces_shared_history(
    checkout: Path, filename: str, content: str, message: str
) -> None:
    """Apply complete history checks through the dbt metadata adapter."""
    (checkout / filename).write_text(content)
    with pytest.raises(ValueError, match=message):
        RELEASE.check_release(checkout, 'v0.0.0')


@pytest.mark.parametrize('module', [False, True])
def test_release_cli_preserves_script_and_module_entry_points(
    checkout: Path, module: bool
) -> None:
    """Reuse the same validator through both supported invocation forms."""
    command = ['-m', 'scripts.check_release'] if module else [str(SCRIPT)]
    result = subprocess.run(
        [sys.executable, *command, '--root', str(checkout), '--version', 'v0.0.0'],
        cwd=SCRIPT.parents[1],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr


@pytest.mark.parametrize(
    'version',
    ['v00.0.0', 'main', '../0.0.0', '0.0.0rc1'],
)
def test_release_rejects_invalid_versions(
    checkout: Path,
    version: str,
) -> None:
    """Reject versions that do not use the MAJOR.MINOR.PATCH format."""
    with pytest.raises(ValueError, match='MAJOR.MINOR.PATCH'):
        RELEASE.check_release(checkout, version)


@pytest.mark.parametrize(
    'filename',
    ['pyproject.toml', 'dbt_project.yml', 'uv.lock'],
)
def test_release_rejects_version_drift(
    checkout: Path,
    filename: str,
) -> None:
    """
    Reject source metadata whose versions drift from the requested release.
    """
    path = checkout / filename
    path.write_text(path.read_text().replace('0.0.0', '0.1.0'))
    with pytest.raises(ValueError, match='versions must match'):
        RELEASE.check_release(checkout, 'v0.0.0')


@pytest.mark.parametrize(
    'locked_names',
    [[], ['unrelated-source'], ['example-source', 'EXAMPLE_SOURCE']],
)
def test_release_requires_one_normalized_root(
    checkout: Path,
    locked_names: list[str],
) -> None:
    """
    Reject absent or ambiguous roots after applying standard normalization.
    """
    content = '\n'.join(
        f'[[package]]\nname = "{name}"\nversion = "0.0.0"\n' for name in locked_names
    )
    (checkout / 'uv.lock').write_text(content or 'package = []\n')
    with pytest.raises(
        ValueError, match='exactly one package.*normalized project name'
    ):
        RELEASE.check_release(checkout, 'v0.0.0')


def test_release_requires_record_and_archive_link(
    checkout: Path,
) -> None:
    """Require both a release record and an archive link."""
    record = checkout / 'docs/releases/v0.0.0.md'
    record.unlink()
    with pytest.raises(ValueError, match='Missing release document'):
        RELEASE.check_release(checkout, 'v0.0.0')
    record.write_text('# Example Source v0.0.0\n')
    (record.parent / 'README.md').write_text('# Empty Archive\n')
    with pytest.raises(ValueError, match='must link'):
        RELEASE.check_release(checkout, 'v0.0.0')


# !SECTION
