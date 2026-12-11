# test_policy_contracts.py
# demo-dbt-travel/qa
#
# Copyright © 2026 Dagitali LLC. All rights reserved.
#
# Consumer policy acceptance checks using Popo's public CLI.
#
# Responsibilities
# - Exercise configured headers and import boundaries with fictional
#   identities.
# - Verify YAML discovery, action interfaces, safety and provenance without
#   executing workflow code.
#
# Maintainer Notes
# - Keep fixtures offline and call existing validators rather than copying them.

"""Verify policy adoption with isolated valid and deliberately invalid consumers."""

import hashlib
import json
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest

# SECTION: CONSTANTS


ROOT = Path(__file__).resolve().parents[1]
NOTICE = 'Copyright Example Contributors'
HEADER_POLICY = (ROOT / 'pyproject.toml').read_text()
HEADER_POLICY = HEADER_POLICY.replace(
    'project = "demo-dbt-travel"', 'project = "Example Source"'
)
HEADER_POLICY = HEADER_POLICY.replace(
    'name = "demo-dbt-travel"', 'name = "example-source"'
)
HEADER_POLICY = HEADER_POLICY.replace('# demo-dbt-travel\n', '# Example Source\n', 1)
HEADER_POLICY = HEADER_POLICY.replace(
    'Copyright © 2026 Dagitali LLC. All rights reserved.', NOTICE
)


# !SECTION


# SECTION: PROTECTED FUNCTIONS


def _check(root: Path, command: str) -> subprocess.CompletedProcess[str]:
    """Run one read-only native checker against an isolated consumer."""
    return subprocess.run(
        [sys.executable, '-m', 'popo', command, '--root', str(root)],
        capture_output=True,
        text=True,
        check=False,
    )


# !SECTION


# SECTION: FIXTURES


@pytest.fixture(name='header_consumer')
def header_consumer_fixture(tmp_path: Path) -> Path:
    """Create a consumer with project-specific identity and strict data files."""
    (tmp_path / 'pyproject.toml').write_text(HEADER_POLICY)
    (tmp_path / 'README.md').write_text(
        '<!--\nREADME.md\nExample Source\n\n' + NOTICE + '\n\n'
        'Describe the fixture.\n\nResponsibilities\n- Explain the fixture.\n\n'
        'Maintainer Notes\n- Stay offline.\n-->\n\n# Example\n'
    )
    (tmp_path / 'fixture.json').write_text('{"value": 1}\n')
    return tmp_path


# !SECTION


# SECTION: TESTS


@pytest.mark.parametrize('suffix', ['yml', 'yaml'])
@pytest.mark.parametrize(
    'problem',
    ['', 'input', 'target'],
)
def test_automation_contracts_validate_local_calls_without_execution(
    tmp_path: Path,
    problem: str,
    suffix: str,
) -> None:
    """
    Reject undeclared inputs and missing actions without running shell code.
    """
    (tmp_path / 'pyproject.toml').write_text(HEADER_POLICY)
    for auxiliary in (
        '.github/dependabot.yml',
        '.github/release.yml',
        '.pre-commit-config.yaml',
    ):
        path = tmp_path / auxiliary
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text('{}\n')
    action = tmp_path / f'.github/actions/example/action.{suffix}'
    action.parent.mkdir(parents=True)
    action.write_text(
        'name: Example\ndescription: Example action\ninputs:\n'
        '  value:\n    description: Example input\n    required: true\n'
        'runs:\n  using: composite\n  steps:\n    - shell: bash\n      run: exit 99\n'
    )
    workflow = tmp_path / f'.github/workflows/ci.{suffix}'
    workflow.parent.mkdir(parents=True)
    target = 'missing' if problem == 'target' else 'example'
    input_name = 'undeclared' if problem == 'input' else 'value'
    workflow.write_text(
        'name: Example\non: [workflow_dispatch]\njobs:\n  check:\n'
        '    runs-on: ubuntu-latest\n    steps:\n'
        f'      - uses: ./.github/actions/{target}\n'
        f'        with:\n          {input_name}: fixture\n'
    )
    result = _check(tmp_path, 'check-automation-contracts')
    assert (result.returncode == 0) == (not problem), result.stdout + result.stderr


@pytest.mark.parametrize('pin', ['1.2', '1.1', '1.3'])
def test_dependency_policy_requires_the_declared_runtime_minimum(
    tmp_path: Path,
    pin: str,
) -> None:
    """
    Check canonical minimum constraints without resolving or installing
    packages.
    """
    metadata = tmp_path / 'pyproject.toml'
    metadata.write_text(
        '[project]\nname = "example-source"\n'
        'dependencies = ["example-lib>=1.2,<2"]\n'
        '[tool.popo.dependencies]\nmetadata = "pyproject.toml"\n'
        'requirements = "lowest.txt"\nmode = "minimum-constraints"\n'
    )
    constraints = tmp_path / 'lowest.txt'
    constraints.write_text(f'example-lib=={pin}\n')
    before = constraints.read_bytes()
    result = _check(tmp_path, 'check-dependency-boundaries')
    assert (result.returncode == 0) == (pin == '1.2'), result.stdout + result.stderr
    assert constraints.read_bytes() == before


def test_header_policy_accepts_another_project_without_writing_files(
    header_consumer: Path,
) -> None:
    """Support caller-owned identity while preserving strict source data."""
    before = {p.name: p.read_bytes() for p in header_consumer.iterdir()}
    result = _check(header_consumer, 'check-file-headers')
    assert result.returncode == 0, result.stdout + result.stderr
    assert before == {p.name: p.read_bytes() for p in header_consumer.iterdir()}


@pytest.mark.parametrize(
    ('old', 'new'),
    [
        ('README.md', 'another.md'),
        ('Example Source', 'Wrong Project'),
        (NOTICE, 'Wrong Notice'),
        ('Describe the fixture.\n\n', ''),
        ('Maintainer Notes', 'Unrelated Notes'),
    ],
)
def test_header_policy_rejects_broken_identity_or_structure(
    header_consumer: Path,
    old: str,
    new: str,
) -> None:
    """Keep identity, purpose and maintenance roles mandatory."""
    path = header_consumer / 'README.md'
    path.write_text(path.read_text().replace(old, new))
    result = _check(header_consumer, 'check-file-headers')
    assert result.returncode != 0
    assert 'README.md' in result.stdout


@pytest.mark.parametrize(
    ('source', 'valid'),
    [
        ('from pathlib import Path\n', True),
        ('import yaml\n', False),
        ('from scripts import check_release\n', False),
    ],
)
def test_release_history_import_boundary_is_native_and_read_only(
    tmp_path: Path, source: str, valid: bool
) -> None:
    """Keep reusable history checks independent of adapters and third parties."""
    (tmp_path / 'pyproject.toml').write_text(HEADER_POLICY)
    path = tmp_path / 'scripts/check_release_records.py'
    path.parent.mkdir()
    path.write_text(source + "raise RuntimeError('must not execute')\n")
    before = path.read_bytes()
    result = _check(tmp_path, 'check-python-boundaries')
    assert (result.returncode == 0) == valid, result.stdout + result.stderr
    assert path.read_bytes() == before
    if not valid:
        assert path.name in result.stdout


@pytest.mark.parametrize('suffix', ['yml', 'yaml'])
def test_workflow_safety_covers_both_yaml_suffixes(tmp_path: Path, suffix: str) -> None:
    """Reject privileged triggers independently of the supported filename suffix."""
    (tmp_path / 'pyproject.toml').write_text(HEADER_POLICY)
    path = tmp_path / f'.github/workflows/example.{suffix}'
    path.parent.mkdir(parents=True)
    path.write_text('name: Example\non: [pull_request_target]\njobs: {}\n')
    before = path.read_bytes()
    result = _check(tmp_path, 'check-repository-safety')
    assert result.returncode != 0
    assert 'pull_request_target' in result.stdout
    assert path.name in result.stdout
    assert path.read_bytes() == before


@pytest.mark.parametrize('suffix', ['yml', 'yaml', 'yotherml'])
@pytest.mark.parametrize(
    'directory', ['.github/workflows', '.github/actions/setup-python-project', 'models']
)
def test_yaml_header_rules_keep_directory_identity(
    header_consumer: Path, suffix: str, directory: str
) -> None:
    """Apply the adopted identity and directory rules to both YAML formats."""
    basename = 'action' if '/actions/' in directory else 'example'
    path = header_consumer / directory / f'{basename}.{suffix}'
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        f'# {path.name}\n# Example Source/{directory}\n#\n# {NOTICE}\n#\n'
        '# Describe the fixture.\n#\n# Responsibilities\n# - Keep data explicit.\n#\n'
        '# Maintainer Notes\n# - Stay offline.\n\nname: Example\n'
    )
    result = _check(header_consumer, 'check-file-headers')
    if suffix == 'yotherml':
        assert result.returncode != 0
        assert path.name in result.stdout
        assert 'unclassified' in result.stdout
        return
    assert result.returncode == 0, result.stdout + result.stderr
    path.write_text(path.read_text().replace('Example Source/', 'Wrong Source/'))
    result = _check(header_consumer, 'check-file-headers')
    assert result.returncode != 0
    assert path.name in result.stdout


@pytest.mark.parametrize('suffix', ['yml', 'yaml'])
def test_yaml_workflow_provenance_rejects_checksum_drift(
    tmp_path: Path, suffix: str
) -> None:
    """Require reviewed manifest bytes for either supported workflow suffix."""
    policy = tomllib.loads(HEADER_POLICY)['tool']['popo']['upstream']
    patterns = [pattern for pattern in policy['include'] if '/workflows/' in pattern]
    (tmp_path / 'pyproject.toml').write_text(
        '[tool.popo.upstream]\nmanifests = ["upstream.json"]\n'
        f'include = {json.dumps(patterns)}\nrequire-pinned = true\n'
    )
    workflow = tmp_path / f'.github/workflows/example.{suffix}'
    workflow.parent.mkdir(parents=True)
    workflow.write_text('name: Example\non: [workflow_dispatch]\njobs: {}\n')
    manifest = json.loads((ROOT / 'upstream.json').read_text())
    entry = next(
        entry
        for entry in manifest['files']
        if entry['path'] == '.github/workflows/ci.yml'
    )
    entry['path'] = workflow.relative_to(tmp_path).as_posix()
    entry['sha256'] = hashlib.sha256(workflow.read_bytes()).hexdigest()
    entry['customization']['reason'] = 'Use an isolated consumer workflow fixture.'
    manifest['files'] = [entry]
    (tmp_path / 'upstream.json').write_text(json.dumps(manifest))
    result = _check(tmp_path, 'check-upstream-manifests')
    assert result.returncode == 0, result.stdout + result.stderr
    workflow.write_text(workflow.read_text() + '# unreviewed change\n')
    before = workflow.read_bytes()
    result = _check(tmp_path, 'check-upstream-manifests')
    assert result.returncode != 0
    assert 'local SHA-256 mismatch' in result.stdout
    assert workflow.read_bytes() == before


# !SECTION
