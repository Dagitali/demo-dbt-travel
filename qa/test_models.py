# test_models.py
# demo-dbt-travel/qa
#
# Copyright © 2026 Dagitali LLC. All rights reserved.
#
# Offline model replay, correction and deletion regression coverage.
#
# Responsibilities
# - Build isolated synthetic warehouses and verify output contracts.
# - Check partition replacement after upstream corrections and deletions.
#
# Maintainer Notes
# - Keep behavior and documentation aligned with canonical project sources.

"""
Exercise package models, repeat builds and deletion/correction reconciliation.
"""

import importlib.util
from pathlib import Path

import duckdb

# SECTION: CONSTANTS


SCRIPT = Path(__file__).resolve().parents[1] / 'scripts/demo.py'
SPEC = importlib.util.spec_from_file_location('demo', SCRIPT)
assert SPEC and SPEC.loader
DEMO = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(DEMO)


# !SECTION


# SECTION: TESTS


def test_models_replay_and_corrections(
    tmp_path: Path,
) -> None:
    """Verify repeat builds and reconcile source deletions and corrections."""
    path = tmp_path / 'weather.duckdb'
    DEMO.load_fixture(path)
    DEMO.build(path)
    DEMO.build(path)
    with duckdb.connect(str(path)) as con:
        assert con.execute(
            'select count(*) from analytics.fct_weather_risk'
        ).fetchone() == (24,)
        assert con.execute(
            'select count(*) from analytics.mart_airport_day'
        ).fetchone() == (6,)
        con.execute(
            "delete from raw.weather where station='KBOS' "
            "and observation_date='2026-11-29' and wind_kmh=45"
        )
        con.execute(
            "update raw.weather set wind_kmh=60 where station='KJFK' "
            "and observation_date='2026-11-29' and wind_kmh=12"
        )
    DEMO.build(path)
    with duckdb.connect(str(path)) as con:
        assert con.execute(
            'select count(*) from analytics.fct_weather_risk'
        ).fetchone() == (23,)
        assert con.execute(
            'select elevated_observations from analytics.mart_airport_day '
            "where station='KJFK' "
            "and observation_date='2026-11-29'"
        ).fetchone() == (3,)


# !SECTION
