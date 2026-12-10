-- valid_metrics.sql
-- demo-travel-dbt/tests
--
-- Copyright © 2026 Dagitali LLC. All rights reserved.
--
-- valid_metrics shared weather analytics SQL contract.
--
-- Responsibilities
-- - valid_metrics shared weather analytics SQL contract.
--
-- Maintainer Notes
-- - Preserve model semantics and consumer data compatibility.

select * from {{ ref('mart_airport_day') }}
where elevated_observation_pct not between 0 and 100
   or elevated_observations + unknown_observations > observations
   or incomplete_observations > observations
