# test_delivery.py
# demo-dbt-travel/qa
#
# Copyright © 2026 Dagitali LLC. All rights reserved.
#
# Offline regression coverage for the tagged-source delivery boundary.
#
# Responsibilities
# - Exercise the actual CD tag-selection shell in disposable Git repositories.
#
# Maintainer Notes
# - Never mutate checkout tags, contact GitHub or invoke publication.

"""
Test annotated-tag and default-branch ancestry gates from the CD workflow.
"""

import os
import subprocess
from pathlib import Path

import pytest
import yaml

# SECTION: CONSTANTS


ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = yaml.safe_load((ROOT / '.github/workflows/cd.yml').read_text())
TAG_SCRIPT = next(
    step['run']
    for step in WORKFLOW['jobs']['build']['steps']
    if step.get('id') == 'tag'
)


# !SECTION


# SECTION: TESTS


@pytest.mark.parametrize(
    'case', ['valid', 'lightweight', 'invalid-version', 'unreachable']
)
def test_cd_selects_only_annotated_release_on_default_history(
    tmp_path: Path, case: str
) -> None:
    """
    Verify tag selection only accepts annotated releases on default history.
    """
    env = {
        **os.environ,
        'GIT_CONFIG_NOSYSTEM': '1',
        'GIT_CONFIG_GLOBAL': os.devnull,
        'GIT_AUTHOR_NAME': 'Fixture',
        'GIT_AUTHOR_EMAIL': 'fixture@example.invalid',
        'GIT_COMMITTER_NAME': 'Fixture',
        'GIT_COMMITTER_EMAIL': 'fixture@example.invalid',
        'DEFAULT_BRANCH': 'main',
        'RELEASE_TAG': 'v00.0.0' if case == 'invalid-version' else 'v0.0.0',
        'GITHUB_OUTPUT': str(tmp_path / 'outputs'),
    }

    def git(
        *args: str,
    ) -> str:
        return subprocess.check_output(['git', *args], cwd=tmp_path, env=env, text=True)

    git('init', '-b', 'main')
    git('commit', '--allow-empty', '-m', 'Fixture root')
    original = git('rev-parse', 'HEAD').strip()
    git('update-ref', 'refs/remotes/origin/main', original)
    if case == 'unreachable':
        git('checkout', '--orphan', 'unrelated')
        git('commit', '--allow-empty', '-m', 'Unrelated root')
    if case == 'lightweight':
        git('tag', 'v0.0.0')
    else:
        git('tag', '-a', env['RELEASE_TAG'], '-m', 'Fixture tag')
    result = subprocess.run(
        ['bash', '-c', TAG_SCRIPT],
        cwd=tmp_path,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    if case == 'valid':
        assert result.returncode == 0, result.stderr
        assert git('rev-parse', 'HEAD').strip() == original
        expected_object = git('rev-parse', 'refs/tags/v0.0.0').strip()
        assert (tmp_path / 'outputs').read_text() == (f'tag_object={expected_object}\n')
        assert (
            subprocess.run(
                ['git', 'symbolic-ref', '-q', 'HEAD'],
                cwd=tmp_path,
                env=env,
                check=False,
            ).returncode
            != 0
        )
    else:
        assert result.returncode != 0
        assert not (tmp_path / 'outputs').exists()


# !SECTION
