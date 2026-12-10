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
SETTINGS = ACTION['runs']['steps'][0]['run']
PR = yaml.safe_load((ROOT / '.github/workflows/pr.yml').read_text())
ROUTING = PR['jobs']['guard']['steps'][0]['run']


# !SECTION


# SECTION: TESTS


@pytest.mark.parametrize('override', ['', '3.14'])
def test_setup_resolves_version_file_or_explicit_override(
    tmp_path: Path, override: str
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
    assert output.read_text() == f'python-version={override or "3.13"}\n'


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
