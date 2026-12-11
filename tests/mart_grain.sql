-- mart_grain.sql
-- demo-dbt-travel/tests
--
-- Copyright © 2026 Dagitali LLC. All rights reserved.
--
-- mart_grain shared weather analytics SQL contract.
--
-- Responsibilities
-- - mart_grain shared weather analytics SQL contract.
--
-- Maintainer Notes
-- - Preserve model semantics and consumer data compatibility.

select station, observation_date, count(*) from {{ ref('mart_airport_day') }}
group by 1, 2 having count(*) != 1
