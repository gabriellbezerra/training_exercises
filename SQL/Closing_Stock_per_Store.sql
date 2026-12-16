-- 6. Closing Stock per Store
--
-- Difficulty: Medium
-- Topics: Data Modelling, Joins, Aggregations
--
-- stock_snapshots is a periodic snapshot: one row per product
-- per store at the end of each day, with the following columns:
--
-- - day (yyyy-MM-dd)
-- - store_id
-- - product_id
-- - units (units on hand)
--
-- Stock cannot be summed across days.
--
-- For each store, return:
-- - store_id
-- - closing_day: the last day that store has snapshots.
-- - units: total units across products on that day.
--
-- Stores may stop reporting on different days.
--
-- Row order does not matter; column names must match.
-- Null-handling and edge cases are covered by hidden tests.
--
-- Dataset preview:
--
-- stock_snapshots
--
-- | day        | store_id | product_id | units |
-- |------------|----------|------------|-------|
-- | 2025-03-01 |    1     |     12     |  40   |
-- | 2025-03-01 |    1     |     13     |  25   |
-- | 2025-03-02 |    1     |     12     |  32   |
-- | 2025-03-02 |    1     |     13     |  30   |
-- | 2025-03-01 |    2     |     12     |  30   |
-- | 2025-03-01 |    2     |     13     |  20   |
--
-- Expected output:
--
-- | store_id | closing_day | units |
-- |----------|-------------|-------|
-- |    1     | 2025-03-02  |  62   |
-- |    2     | 2025-03-01  |  50   |
--
-- Related concepts:
-- - Facts and dimensions.
-- - Additive and semi-additive measures.
-- - trunc / add_months.
-- - Joins (inner, left, right and full).
-- - Duplicate-key fan-out.

WITH base AS (
    SELECT
        store_id,
        day AS closing_day,
        SUM(units) AS units,
        ROW_NUMBER() OVER (PARTITION BY store_id ORDER BY day DESC) AS rank
    FROM stock_snapshots
    GROUP BY day, store_id
)

SELECT
    store_id,
    closing_day,
    units
FROM base
WHERE rank = 1
