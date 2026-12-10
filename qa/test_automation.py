# test_automation.py
# demo-travel-dbt/qa
#
# Copyright © 2026 Dagitali LLC. All rights reserved.
#
# Offline coverage for configurable setup and pull-request routing.
#
# Responsibilities
# - Execute workflow input validation without installing tools or contacting
#   GitHub.
# - Check configurable routing and version-file fallback in isolated
#   directories.
#
# Maintainer Notes
# - Load the actual action and workflow scripts to verify their public
#   behavior.

"""
Exercise shared automation inputs and routing with no hosted dependencies.
"""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

# SECTION: CONSTANTS


ROOT = Path(__file__).resolve().parents[1]
ACTION = yaml.safe_load(
    (ROOT / '.github/actions/setup-python-project/action.yml').read_text()
)
CACHE_SETTINGS = next(
    step['run'] for step in ACTION['runs']['steps'] if step.get('id') == 'cache'
)
PR = yaml.safe_load((ROOT / '.github/workflows/pr.yml').read_text())
ROUTING = PR['jobs']['guard']['steps'][0]['run']
SETTINGS = ACTION['runs']['steps'][0]['run']


# !SECTION


# SECTION: TESTS


@pytest.mark.parametrize('report_status', [0, 1])
def test_environment_report_uses_consumer_commands_without_setup(
    tmp_path: Path,
    report_status: int,
) -> None:
    """Report an unrelated consumer's environment and preserve command failure."""
    reporter = tmp_path / 'report.py'
    reporter.write_text(
        'import sys\nprint("example-package 1.2.3")\nsys.exit(int(sys.argv[1]))\n'
    )
    before = sorted(tmp_path.iterdir())
    result = subprocess.run(
        [
            'make',
            '-f',
            str(ROOT / '.make/python.mk'),
            'report-environment',
            f'PYTHON="{sys.executable}"',
            f'VENV_DIR={tmp_path / 'environment'}',
            (
                f'ENVIRONMENT_REPORT_COMMAND="{sys.executable}" '
                f'"{reporter}" {report_status}'
            ),
            'DEV_INSTALL_COMMAND=false',
            'DEV_CHECK_COMMAND=false',
        ],
        cwd=tmp_path,
        env={**os.environ, 'VIRTUAL_ENV': ''},
        capture_output=True,
        text=True,
        check=False,
    )
    assert (result.returncode == 0) == (report_status == 0), result.stderr
    assert 'Python ' in result.stdout
    assert 'example-package 1.2.3' in result.stdout
    assert sorted(tmp_path.iterdir()) == before


@pytest.mark.parametrize(
    'audit_status',
    [0, 1],
)
def test_audit_preserves_findings_and_failure_without_setup(
    tmp_path: Path,
    audit_status: int,
) -> None:
    """
    Run a caller-selected auditor without setup and retain failing reports.
    """
    requirements = tmp_path / 'requirements.txt'
    requirements.write_text('example-package==1.2.3\n')
    report = tmp_path / 'reports' / 'findings.json'
    runner = tmp_path / 'auditor.py'
    runner.write_text(
        'import pathlib, sys\n'
        'pathlib.Path(sys.argv[1]).write_text("[]\\n")\n'
        'sys.exit(int(sys.argv[2]))\n'
    )
    tools = tmp_path / 'audit-tools'
    result = subprocess.run(
        [
            'make',
            'audit',
            f'AUDIT_ENV_DIR={tools}',
            f'AUDIT_REQUIREMENTS={requirements}',
            f'AUDIT_FILENAME={report}',
            (
                f'AUDIT_RUN_COMMAND="{sys.executable}" "{runner}" '
                f'"{report}" {audit_status}'
            ),
            'AUDIT_EXPORT_COMMAND=false',
            'AUDIT_SETUP_COMMAND=false',
        ],
        cwd=ROOT,
        env={**os.environ, 'VIRTUAL_ENV': ''},
        capture_output=True,
        text=True,
        check=False,
    )
    assert (result.returncode == 0) == (audit_status == 0), result.stderr
    assert report.read_text() == '[]\n'
    assert requirements.read_text() == 'example-package==1.2.3\n'
    assert not tools.exists()


def test_audit_requires_explicit_setup_for_missing_requirements(
    tmp_path: Path,
) -> None:
    """Fail without preparing tools, exporting inputs or invoking the auditor."""
    report = tmp_path / 'reports' / 'findings.json'
    result = subprocess.run(
        [
            'make',
            'audit',
            f'AUDIT_ENV_DIR={tmp_path / 'audit-tools'}',
            f'AUDIT_REQUIREMENTS={tmp_path / 'requirements.txt'}',
            f'AUDIT_FILENAME={report}',
            'AUDIT_RUN_COMMAND=true',
            'AUDIT_EXPORT_COMMAND=true',
            'AUDIT_SETUP_COMMAND=true',
        ],
        cwd=ROOT,
        env={**os.environ, 'VIRTUAL_ENV': ''},
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode != 0
    assert 'run audit-setup explicitly' in result.stderr
    assert list(tmp_path.iterdir()) == []


@pytest.mark.parametrize(
    'collision',
    ['development', 'active'],
)
def test_audit_setup_rejects_environment_reuse(
    tmp_path: Path,
    collision: str,
) -> None:
    """
    Reject shared audit environments before exporting or installing tools.
    """
    development = tmp_path / 'development'
    tools = development if collision == 'development' else tmp_path / 'audit-tools'
    result = subprocess.run(
        [
            'make',
            'audit-setup',
            f'VENV_DIR={development}',
            f'AUDIT_ENV_DIR={tools}',
            f'AUDIT_REQUIREMENTS={tmp_path / 'requirements.txt'}',
            f'AUDIT_FILENAME={tmp_path / 'audit.json'}',
            'AUDIT_EXPORT_COMMAND=false',
            'AUDIT_SETUP_COMMAND=false',
        ],
        cwd=ROOT,
        env={**os.environ, 'VIRTUAL_ENV': str(tools) if collision == 'active' else ''},
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode != 0
    assert f'must not reuse the {collision} environment' in result.stderr
    assert not tools.exists()
    assert not (tmp_path / 'requirements.txt').exists()


@pytest.mark.parametrize(
    'problem',
    ['selection', 'development', 'active'],
)
def test_dependency_environment_validation_is_read_only(
    tmp_path: Path,
    problem: str,
) -> None:
    """Reject invalid boundaries and environment reuse before any installation."""
    development = tmp_path / 'development'
    selected = development if problem == 'development' else tmp_path / 'dependencies'
    active = selected if problem == 'active' else tmp_path / 'active'
    boundary = 'unsupported' if problem == 'selection' else 'lowest'
    result = subprocess.run(
        [
            'make',
            'dependency-environment',
            f'DEPENDENCY_BOUNDARY={boundary}',
            f'DEPENDENCY_ENV_DIR={selected}',
            f'VENV_DIR={development}',
        ],
        cwd=ROOT,
        env={**os.environ, 'VIRTUAL_ENV': str(active)},
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode != 0
    assert 'must be lowest or newest' in result.stderr or 'environment' in result.stderr
    assert not selected.exists()


@pytest.mark.parametrize(
    'collision',
    ['development', 'tools', 'active'],
)
def test_inventory_setup_rejects_environment_reuse(
    tmp_path: Path,
    collision: str,
) -> None:
    """Keep inventory generation separate from runtime and contributor tools."""
    development = tmp_path / 'development'
    runtime = development if collision == 'development' else tmp_path / 'runtime'
    tools = runtime if collision == 'tools' else tmp_path / 'tools'
    active = runtime if collision == 'active' else tmp_path / 'active'
    result = subprocess.run(
        [
            'make',
            'sbom-setup',
            f'VENV_DIR={development}',
            f'RUNTIME_ENV_DIR={runtime}',
            f'SBOM_ENV_DIR={tools}',
            'RUNTIME_SETUP_COMMAND=true',
            'SBOM_SETUP_COMMAND=true',
            f'PY="{sys.executable}"',
        ],
        cwd=ROOT,
        env={**os.environ, 'VIRTUAL_ENV': str(active)},
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode != 0
    assert 'distinct' in result.stderr or 'active environment' in result.stderr
    assert not runtime.exists()
    assert not tools.exists()


@pytest.mark.parametrize(
    ('rules', 'head', 'repository', 'event', 'success'),
    [
        ({}, 'any-branch', 'example/fork', 'pull_request', True),
        (
            {'develop': {'head_pattern': 'feature/.*'}},
            'feature/review',
            'example/fork',
            'pull_request',
            True,
        ),
        (
            {'develop': {'head_pattern': 'feature/.*'}},
            'release/1.2.0',
            'example/source',
            'pull_request',
            False,
        ),
        (
            {'develop': {'head_pattern': '.*', 'same_repository': True}},
            'feature/review',
            'example/fork',
            'pull_request',
            False,
        ),
        (
            {'develop': {'head_pattern': '.*', 'unknown': True}},
            'feature/review',
            'example/source',
            'pull_request',
            False,
        ),
        (
            {'develop': {'head_pattern': 'feature/.*'}},
            '',
            '',
            'merge_group',
            True,
        ),
    ],
)
def test_pr_routing_uses_configured_policy(
    rules: dict[str, dict[str, object]],
    head: str,
    repository: str,
    event: str,
    success: bool,
) -> None:
    """
    Keep routing configurable while rejecting violations of selected rules.
    """
    result = subprocess.run(
        [sys.executable, '-c', ROUTING],
        env={
            **os.environ,
            'RULES': json.dumps(rules),
            'EVENT_NAME': event,
            'BASE_REF': 'develop',
            'HEAD_REF': head,
            'HEAD_REPOSITORY': repository,
            'REPOSITORY': 'example/source',
        },
        capture_output=True,
        text=True,
        check=False,
    )
    assert (result.returncode == 0) == success, result.stderr


@pytest.mark.parametrize(
    'change',
    [
        {'INSTALL_PROJECT': 'yes'},
        {'INSTALL_TARGET': '--eval=anything'},
        {'REQUESTED_PYTHON': '3.13\nunexpected=value'},
        {'PYTHON_VERSION_FILE': 'missing-file'},
    ],
)
def test_setup_rejects_invalid_inputs(
    tmp_path: Path,
    change: dict[str, str],
) -> None:
    """Fail before setup when action inputs cannot be interpreted safely."""
    (tmp_path / '.python-version').write_text('3.13\n')
    output = tmp_path / 'outputs'
    result = subprocess.run(
        ['bash', '-c', SETTINGS],
        cwd=tmp_path,
        env={
            **os.environ,
            'REQUESTED_PYTHON': '',
            'PYTHON_VERSION_FILE': '.python-version',
            'INSTALL_PROJECT': 'true',
            'INSTALL_TARGET': 'install',
            'GITHUB_OUTPUT': str(output),
            **change,
        },
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode != 0
    assert not output.exists()


@pytest.mark.parametrize(
    ('directory', 'paths', 'expected'),
    [
        ('.', 'uv.lock', ['./uv.lock']),
        (
            'nested project/',
            'pyproject.toml\nrequirements/*.txt',
            ['nested project/pyproject.toml', 'nested project/requirements/*.txt'],
        ),
        ('.', '\nuv.lock\r\n\npyproject.toml\r\n', ['./uv.lock', './pyproject.toml']),
        ('.', '', []),
        ('.', '\n\r\n', []),
    ],
)
def test_setup_resolves_cache_paths_without_expanding_globs(
    tmp_path: Path,
    directory: str,
    paths: str,
    expected: list[str],
) -> None:
    """Scope every cache input to the selected project and reject empty lists."""
    (tmp_path / 'uv.lock').touch()
    requirements = tmp_path / 'nested project' / 'requirements'
    requirements.mkdir(parents=True)
    (requirements / 'lowest.txt').touch()
    output = tmp_path / 'outputs'
    result = subprocess.run(
        ['bash', '-c', CACHE_SETTINGS],
        cwd=tmp_path,
        env={
            **os.environ,
            'PROJECT_DIRECTORY': directory,
            'CACHE_DEPENDENCY_PATHS': paths,
            'GITHUB_OUTPUT': str(output),
        },
        capture_output=True,
        text=True,
        check=False,
    )
    if expected:
        assert result.returncode == 0, result.stderr
        lines = output.read_text().splitlines()
        name, delimiter = lines[0].split('<<')
        assert name == 'dependency-globs'
        assert lines[-1] == delimiter
        assert lines[1:-1] == expected
    else:
        assert result.returncode == 2
        assert 'at least one path or glob' in result.stderr
        assert not output.exists()
    assert (tmp_path / 'uv.lock').read_bytes() == b''


@pytest.mark.parametrize('override', ['', '3.14'])
def test_setup_resolves_version_file_or_explicit_override(
    tmp_path: Path,
    override: str,
) -> None:
    """Use the selected project version file unless a caller overrides it."""
    (tmp_path / 'custom-python-version').write_text('3.13\n')
    output = tmp_path / 'outputs'
    result = subprocess.run(
        ['bash', '-c', SETTINGS],
        cwd=tmp_path,
        env={
            **os.environ,
            'REQUESTED_PYTHON': override,
            'PYTHON_VERSION_FILE': 'custom-python-version',
            'INSTALL_PROJECT': 'false',
            'INSTALL_TARGET': 'setup_tools',
            'GITHUB_OUTPUT': str(output),
        },
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    assert output.read_text() == f'python-version={override or '3.13'}\n'


# !SECTION
