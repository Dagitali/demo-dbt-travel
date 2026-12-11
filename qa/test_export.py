# test_export.py
# demo-dbt-travel/qa
#
# Copyright © 2026 Dagitali LLC. All rights reserved.
#
# Regression coverage for deterministic source bundles and pins.
#
# Responsibilities
# - Verify content checksums and immutable Git identity.
# - Reject mutable references and exclude consumer-owned profiles.
#
# Maintainer Notes
# - Keep behavior and documentation aligned with canonical project sources.

"""Verify deterministic bundles retain the exact Git commit identity."""

import gzip
import hashlib
import io
import json
import subprocess
import sys
import tarfile
from pathlib import Path

import pytest

# SECTION: CONSTANTS


ROOT = Path(__file__).resolve().parents[1]


# !SECTION


# SECTION: TESTS


def test_export_is_deterministic_and_pinned(
    tmp_path: Path,
) -> None:
    """Verify exports are reproducible and pinned to the requested revision."""
    revision = subprocess.check_output(
        ['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True
    ).strip()
    outputs = [tmp_path / 'first', tmp_path / 'second']
    for output in outputs:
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
    content = (outputs[0] / 'travel-analytics.tar.gz').read_bytes()
    assert content == (outputs[1] / 'travel-analytics.tar.gz').read_bytes()
    original = subprocess.check_output(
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
    )
    assert content == gzip.compress(original, compresslevel=6, mtime=0)
    pin = json.loads((outputs[0] / 'dbt-package.json').read_text())
    assert pin['revision'] == revision
    assert pin['repository'] == 'https://github.com/Dagitali/demo-dbt-travel'
    assert pin['sha256'] == hashlib.sha256(content).hexdigest()
    with tarfile.open(fileobj=io.BytesIO(gzip.decompress(content))) as archive:
        assert archive.pax_headers is not None
        assert archive.pax_headers['comment'] == revision
        names = archive.getnames()
        assert 'travel_analytics/LICENSE' in names
        assert 'travel_analytics/models/fct_weather_risk.sql' in names
        assert not any('profiles.yml' in name for name in names)


@pytest.mark.parametrize(
    'options',
    [
        ['--repository', ''],
        ['--prefix', '../outside'],
        ['--archive-name', '/outside.tar.gz'],
        ['--pin-name', '../outside.json'],
        ['--archive-name', 'same', '--pin-name', 'same'],
        ['--archive-name', 'same', '--pin-name', 'SAME'],
        ['--paths', '../outside'],
        ['--paths', '/absolute'],
        ['--paths', ':(glob)**'],
    ],
)
def test_export_rejects_invalid_configuration_before_writing(
    tmp_path: Path,
    options: list[str],
) -> None:
    """Reject ambiguous selections and output paths before creating artifacts."""
    output = tmp_path / 'artifacts'
    result = subprocess.run(
        [
            sys.executable,
            str(ROOT / 'scripts/export_package.py'),
            '--revision',
            'a' * 40,
            '--output',
            str(output),
            *options,
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode != 0
    assert 'ValueError' in result.stderr
    assert list(tmp_path.iterdir()) == []


def test_export_rejects_mutable_refs_and_tree_objects(
    tmp_path: Path,
) -> None:
    """Verify exports reject mutable refs and tree objects."""
    tree = subprocess.check_output(
        ['git', 'rev-parse', 'HEAD^{tree}'], cwd=ROOT, text=True
    ).strip()
    for revision in ('main', 'a' * 39, tree):
        result = subprocess.run(
            [
                sys.executable,
                str(ROOT / 'scripts/export_package.py'),
                '--revision',
                revision,
                '--output',
                str(tmp_path / 'invalid'),
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        assert result.returncode != 0
        assert not (tmp_path / 'invalid').exists()


def test_make_export_accepts_an_unrelated_checkout(
    tmp_path: Path,
) -> None:
    """
    Keep identity, output names and path selection outside shared tooling.
    """
    source = tmp_path / 'source checkout'
    source.mkdir()
    subprocess.run(['git', 'init', '-q', str(source)], check=True)
    (source / 'README.md').write_text('Committed example source.\n')
    (source / 'models').mkdir()
    (source / 'models/example.sql').write_text('select 1\n')
    (source / 'profiles.yml').write_text('Consumer-only configuration.\n')
    subprocess.run(['git', 'add', '.'], cwd=source, check=True)
    subprocess.run(
        [
            'git',
            '-c',
            'user.name=Example Author',
            '-c',
            'user.email=example@example.invalid',
            '-c',
            'commit.gpgsign=false',
            'commit',
            '-qm',
            'Fixture source',
        ],
        cwd=source,
        check=True,
    )
    revision = subprocess.check_output(
        ['git', 'rev-parse', 'HEAD'], cwd=source, text=True
    ).strip()
    (source / 'README.md').write_text('Uncommitted replacement.\n')
    (source / 'untracked.txt').write_text('Untracked content.\n')
    before = subprocess.check_output(['git', 'status', '--porcelain'], cwd=source)
    output = tmp_path / 'export artifacts'
    subprocess.run(
        [
            'make',
            'dist',
            f'PYTHON="{sys.executable}"',
            f'SOURCE_ROOT={source}',
            f'SOURCE_REVISION={revision}',
            f'SOURCE_DIST_DIR={output}',
            'SOURCE_REPOSITORY=https://example.invalid/source',
            'SOURCE_PREFIX=example_package',
            'SOURCE_ARCHIVE_NAME=example-source.tar.gz',
            'SOURCE_PIN_NAME=source-pin.json',
            'SOURCE_PATHS=README.md models',
        ],
        cwd=ROOT,
        check=True,
    )
    assert {path.name for path in output.iterdir()} == {
        'example-source.tar.gz',
        'source-pin.json',
    }
    content = (output / 'example-source.tar.gz').read_bytes()
    assert json.loads((output / 'source-pin.json').read_text()) == {
        'repository': 'https://example.invalid/source',
        'revision': revision,
        'sha256': hashlib.sha256(content).hexdigest(),
    }
    with tarfile.open(output / 'example-source.tar.gz') as archive:
        assert archive.pax_headers['comment'] == revision
        member = archive.extractfile('example_package/README.md')
        assert member is not None
        assert member.read() == b'Committed example source.\n'
        assert archive.getnames() == [
            'example_package',
            'example_package/README.md',
            'example_package/models',
            'example_package/models/example.sql',
        ]
    assert (
        subprocess.check_output(['git', 'status', '--porcelain'], cwd=source) == before
    )


def test_supplied_artifact_directory_is_never_rebuilt(
    tmp_path: Path,
) -> None:
    """
    Reject an empty prebuilt directory without silently exporting a bundle.
    """
    selected = tmp_path / 'selected'
    selected.mkdir()
    result = subprocess.run(
        [
            sys.executable,
            '-m',
            'pytest',
            'qa/e2e/test_source_installation.py',
            '--artifact-dir',
            str(selected),
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode != 0
    assert 'dbt-package.json' in result.stdout
    assert not list(selected.iterdir())


# !SECTION
