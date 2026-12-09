-- stg_weather.sql
-- demo-travel-dbt/models
--
-- Copyright © 2026 Dagitali LLC. All rights reserved.
--
-- stg_weather shared weather analytics SQL contract.
--
-- Responsibilities
-- - stg_weather shared weather analytics SQL contract.
--
-- Maintainer Notes
-- - Preserve model semantics and consumer data compatibility.

select observation_id, station, observed_at, observation_date,
       wind_kmh, visibility_m, source_mode, loaded_at
from {{ source('raw', 'weather') }}
