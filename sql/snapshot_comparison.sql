
-- Data Change Detection & Quality Monitor
-- Database: SQLite
-- Tables: snapshot_1, snapshot_2

-- 1. Count records in Snapshot 1
SELECT COUNT(*) AS total_records
FROM snapshot_1;

-- 2. Count records in Snapshot 2
SELECT COUNT(*) AS total_records
FROM snapshot_2;

-- 3. Identify newly added records
SELECT snapshot_2.*
FROM snapshot_2
LEFT JOIN snapshot_1
    ON snapshot_2.unique_key = snapshot_1.unique_key
WHERE snapshot_1.unique_key IS NULL;

-- 4. Identify deleted records
SELECT snapshot_1.*
FROM snapshot_1
LEFT JOIN snapshot_2
    ON snapshot_1.unique_key = snapshot_2.unique_key
WHERE snapshot_2.unique_key IS NULL;

-- 5. Identify modified records
-- This comparison checks changes in the descriptor column.
SELECT
    s1.unique_key,
    s1.descriptor AS old_descriptor,
    s2.descriptor AS new_descriptor
FROM snapshot_1 s1
INNER JOIN snapshot_2 s2
    ON s1.unique_key = s2.unique_key
WHERE s1.descriptor IS NOT s2.descriptor;

-- 6. Count newly added records
SELECT COUNT(*) AS added_records
FROM snapshot_2
LEFT JOIN snapshot_1
    ON snapshot_2.unique_key = snapshot_1.unique_key
WHERE snapshot_1.unique_key IS NULL;

-- 7. Count deleted records
SELECT COUNT(*) AS deleted_records
FROM snapshot_1
LEFT JOIN snapshot_2
    ON snapshot_1.unique_key = snapshot_2.unique_key
WHERE snapshot_2.unique_key IS NULL;
