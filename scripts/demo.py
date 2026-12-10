# demo.py
# demo-travel-dbt/scripts
#
# Copyright © 2026 Dagitali LLC. All rights reserved.
#
# Synthetic fixture loading and standalone model execution.
#
# Responsibilities
# - Populate a dedicated raw warehouse and execute local dbt builds.
# - Verify the fixture output grain without live service requirements.
#
# Maintainer Notes
# - Use a dedicated demo warehouse; fixture loading replaces raw.weather.

"""Build the shared models from an explicitly synthetic raw-table fixture."""

import json
import os
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path

import duckdb

# SECTION: CONSTANTS


ROOT = Path(__file__).resolve().parents[1]


# !SECTION


# SECTION: FUNCTIONS


def load_fixture(
    path: Path,
) -> None:
    """
    Replace the standalone synthetic raw relation.

    Parameters
    ----------
    path : Path
        Destination DuckDB database, separate from live analytics.

    Raises
    ------
    OSError, duckdb.Error
        If fixture loading or transactional storage fails.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    fixture = json.loads((ROOT / 'fixtures/weather.json').read_text())
    rows = {}
    for station, features in fixture.items():
        for feature in features:
            p = feature['properties']
            observed = datetime.fromisoformat(p['timestamp'].replace('Z', '+00:00'))
            day = observed.astimezone(UTC).date()
            if str(day) not in ('2026-11-28', '2026-11-29'):
                continue
            key = f'{station}:{observed.astimezone(UTC).isoformat()}'
            rows[key] = (
                key,
                station,
                observed,
                day,
                p['windSpeed']['value'],
                p['visibility']['value'],
                'synthetic_fixture',
                datetime.now(UTC),
            )
    with duckdb.connect(str(path)) as con:
        con.execute('CREATE SCHEMA IF NOT EXISTS raw')
        con.execute("""CREATE OR REPLACE TABLE raw.weather (
            observation_id VARCHAR PRIMARY KEY, station VARCHAR,
            observed_at TIMESTAMPTZ, observation_date DATE, wind_kmh DOUBLE,
            visibility_m DOUBLE, source_mode VARCHAR, loaded_at TIMESTAMPTZ)""")
        con.executemany(
            'INSERT INTO raw.weather VALUES (?, ?, ?, ?, ?, ?, ?, ?)',
            list(rows.values()),
        )


def build(
    path: Path,
) -> None:
    """
    Build and test the shared models for the fixture partition.

    Parameters
    ----------
    path : Path
        Absolute DuckDB database containing the raw relation.

    Raises
    ------
    subprocess.CalledProcessError
        If any dbt model or test fails.
    """
    subprocess.run(
        [
            str(Path(sys.executable).with_name('dbt')),
            'build',
            '--project-dir',
            str(ROOT),
            '--profiles-dir',
            str(ROOT),
            '--vars',
            '{"partition_date":"2026-11-29"}',
        ],
        env={
            **os.environ,
            'TRAVEL_WAREHOUSE': str(path.resolve()),
            'DBT_SEND_ANONYMOUS_USAGE_STATS': 'false',
        },
        check=True,
    )


def main() -> None:
    """Run the standalone synthetic demonstration."""
    path = Path(os.environ.get('TRAVEL_WAREHOUSE', ROOT / 'data/travel.duckdb'))
    load_fixture(path)
    build(path)
    with duckdb.connect(str(path)) as con:
        assert con.execute(
            'select count(*) from analytics.fct_weather_risk'
        ).fetchone() == (24,)
        assert con.execute(
            'select count(*) from analytics.mart_airport_day'
        ).fetchone() == (6,)
    print('PASS: 24 synthetic facts and six airport-day rows')


# !SECTION


# SECTION: MAIN ENTRY POINT


if __name__ == '__main__':
    main()


# !SECTION
