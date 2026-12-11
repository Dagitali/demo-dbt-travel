# test_source_installation.py
# demo-dbt-travel/qa/e2e
#
# Copyright © 2026 Dagitali LLC. All rights reserved.
#
# Disposable dbt consumer installation from immutable source artifacts.
#
# Responsibilities
# - Verify source identity and install the exact selected package bytes.
# - Build a consumer model outside the checkout using synthetic raw data.
#
# Maintainer Notes
# - Run explicitly; local dbt dependencies must not contact a package registry.

"""Exercise exported source installation outside the repository checkout."""

import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import tarfile
from pathlib import Path

import duckdb
import yaml

# SECTION: CONSTANTS


ROOT = Path(__file__).resolve().parents[2]


# !SECTION


# SECTION: TESTS


def test_disposable_consumer_installs_selected_source(
    source_artifacts: Path,
    tmp_path: Path,
) -> None:
    """Validate an archive and build a consumer that resolves its public models."""
    archive_path = source_artifacts / 'travel-analytics.tar.gz'
    pin = json.loads((source_artifacts / 'dbt-package.json').read_text())
    revision = subprocess.check_output(
        ['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True
    ).strip()
    assert pin['revision'] == revision
    assert pin['sha256'] == hashlib.sha256(archive_path.read_bytes()).hexdigest()
    installed = tmp_path / 'installed'
    with tarfile.open(archive_path) as archive:
        assert archive.pax_headers['comment'] == revision
        archive.extractall(installed, filter='data')
    package = installed / 'travel_analytics'
    assert not (package / 'profiles.yml').exists()
    name = yaml.safe_load((package / 'dbt_project.yml').read_text())['name']

    # Fixture preparation remains source-owned; model execution uses the bundle.
    spec = importlib.util.spec_from_file_location('demo', ROOT / 'scripts/demo.py')
    assert spec and spec.loader
    demo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(demo)
    warehouse = tmp_path / 'consumer.duckdb'
    demo.load_fixture(warehouse)

    consumer = tmp_path / 'consumer'
    (consumer / 'models').mkdir(parents=True)
    (consumer / 'dbt_project.yml').write_text(
        yaml.safe_dump(
            {
                'name': 'example_consumer',
                'version': '1.0.0',
                'config-version': 2,
                'profile': 'example_consumer',
                'model-paths': ['models'],
            }
        )
    )
    (consumer / 'profiles.yml').write_text(
        yaml.safe_dump(
            {
                'example_consumer': {
                    'target': 'test',
                    'outputs': {
                        'test': {
                            'type': 'duckdb',
                            'path': str(warehouse),
                            'schema': 'analytics',
                            'threads': 1,
                        }
                    },
                }
            }
        )
    )
    (consumer / 'packages.yml').write_text(
        yaml.safe_dump({'packages': [{'local': str(package)}]})
    )
    (consumer / 'models/consumer_summary.sql').write_text(
        "select * from {{ ref('" + name + "', 'mart_airport_day') }}\n"
    )
    env = {**os.environ, 'DBT_SEND_ANONYMOUS_USAGE_STATS': 'false'}
    dbt = Path(sys.executable).with_name('dbt')
    for command in (
        ['deps'],
        ['build', '--vars', '{"partition_date":"2026-11-29"}'],
    ):
        subprocess.run(
            [str(dbt), *command, '--profiles-dir', str(consumer)],
            cwd=consumer,
            env=env,
            check=True,
        )
    with duckdb.connect(str(warehouse)) as connection:
        assert connection.execute(
            'select count(*) from analytics.consumer_summary'
        ).fetchone() == (6,)
        assert connection.execute(
            'select count(*) from analytics.fct_weather_risk'
        ).fetchone() == (24,)


# !SECTION
