-- partition_coverage.sql
-- demo-dbt-travel/tests
--
-- Copyright © 2026 Dagitali LLC. All rights reserved.
--
-- partition_coverage shared weather analytics SQL contract.
--
-- Responsibilities
-- - partition_coverage shared weather analytics SQL contract.
--
-- Maintainer Notes
-- - Preserve model semantics and consumer data compatibility.

-- Every selected day must contain all three airports, even if measures are null.
select station from (values ('KBOS'), ('KJFK'), ('KEWR')) as expected(station)
where station not in (
    select station from {{ ref('mart_airport_day') }}
    where observation_date = cast('{{ var("partition_date") }}' as date)
)
