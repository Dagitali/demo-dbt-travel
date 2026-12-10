# test_policy_contracts.py
# demo-travel-dbt/qa
#
# Copyright © 2026 Dagitali LLC. All rights reserved.
#
# Consumer policy acceptance checks using Popo's public CLI.
#
# Responsibilities
# - Exercise configured header coverage with a fictional project identity.
# - Verify local action inputs and targets without executing workflow code.
#
# Maintainer Notes
# - Keep fixtures offline and call existing validators rather than copying them.

"""Verify policy adoption with isolated valid and deliberately invalid consumers."""

import subprocess
import sys
from pathlib import Path

import pytest

# SECTION: CONSTANTS


ROOT = Path(__file__).resolve().parents[1]
NOTICE = 'Copyright Example Contributors'
HEADER_POLICY = (ROOT / 'pyproject.toml').read_text()
HEADER_POLICY = HEADER_POLICY.replace(
    'project = "demo-travel-dbt"', 'project = "Example Source"'
)
HEADER_POLICY = HEADER_POLICY.replace(
    'name = "demo-travel-dbt"', 'name = "example-source"'
)
HEADER_POLICY = HEADER_POLICY.replace('# demo-travel-dbt\n', '# Example Source\n', 1)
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
    'problem',
    ['', 'input', 'target'],
)
def test_automation_contracts_validate_local_calls_without_execution(
    tmp_path: Path,
    problem: str,
) -> None:
    """
    Reject undeclared inputs and missing actions without running shell code.
    """
    (tmp_path / 'pyproject.toml').write_text(
        '[tool.popo.automation]\nworkflow-globs = [".github/workflows/*.yml"]\n'
        'action-globs = [".github/actions/*/action.yml"]\n'
    )
    action = tmp_path / '.github/actions/example/action.yml'
    action.parent.mkdir(parents=True)
    action.write_text(
        'name: Example\ndescription: Example action\ninputs:\n'
        '  value:\n    description: Example input\n    required: true\n'
        'runs:\n  using: composite\n  steps:\n    - shell: bash\n      run: exit 99\n'
    )
    workflow = tmp_path / '.github/workflows/ci.yml'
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


# !SECTION
