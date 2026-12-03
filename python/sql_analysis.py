
import sqlite3

# Connect to database
connection = sqlite3.connect("data_quality.db")

cursor = connection.cursor()

# SQL query: Count records in Snapshot 1
query = """
SELECT COUNT(*)
FROM snapshot_1;
"""

cursor.execute(query)

result = cursor.fetchone()

print("Total records in Snapshot 1:", result[0])

# SQL query: Count records in Snapshot 2
query = """
SELECT COUNT(*)
FROM snapshot_2;
"""

cursor.execute(query)

result = cursor.fetchone()

print("Total records in Snapshot 2:", result[0])


# Find newly added records

query = """
SELECT snapshot_2.*
FROM snapshot_2
LEFT JOIN snapshot_1
ON snapshot_2.unique_key = snapshot_1.unique_key
WHERE snapshot_1.unique_key IS NULL;
"""

cursor.execute(query)

added_records = cursor.fetchall()

print("\nNEW RECORDS DETECTED:", len(added_records))


# Find deleted records

query = """
SELECT snapshot_1.*
FROM snapshot_1
LEFT JOIN snapshot_2
ON snapshot_1.unique_key = snapshot_2.unique_key
WHERE snapshot_2.unique_key IS NULL;
"""

cursor.execute(query)

deleted_records = cursor.fetchall()

print("DELETED RECORDS DETECTED:", len(deleted_records))


# Find modified records

query = """
SELECT
    s1.unique_key,
    s1.descriptor AS old_descriptor,
    s2.descriptor AS new_descriptor
FROM snapshot_1 s1
INNER JOIN snapshot_2 s2
ON s1.unique_key = s2.unique_key
WHERE s1.descriptor IS NOT s2.descriptor;
"""

cursor.execute(query)

modified_records = cursor.fetchall()

print("MODIFIED RECORDS DETECTED:", len(modified_records))

print("\nMODIFIED RECORD DETAILS")

for record in modified_records:
    print(record)




# Save SQL results into CSV files

import pandas as pd

# Save added records
added_df = pd.read_sql_query(
    """
    SELECT snapshot_2.*
    FROM snapshot_2
    LEFT JOIN snapshot_1
    ON snapshot_2.unique_key = snapshot_1.unique_key
    WHERE snapshot_1.unique_key IS NULL;
    """,
    connection
)
added_df.to_csv(
    "data/processed/sql_added_records.csv",
    index=False
)

# Save deleted records
deleted_query = """
SELECT snapshot_1.*
FROM snapshot_1
LEFT JOIN snapshot_2
ON snapshot_1.unique_key = snapshot_2.unique_key
WHERE snapshot_2.unique_key IS NULL;
"""

deleted_df = pd.read_sql_query(
    deleted_query, connection
)

deleted_df.to_csv(
    "data/processed/sql_deleted_records.csv",
    index=False
)

# Save modified records
modified_df = pd.DataFrame(
    modified_records,
    columns=[
        "unique_key",
        "old_descriptor",
        "new_descriptor"
    ]
)

modified_df.to_csv(
    "data/processed/sql_modified_records.csv",
    index=False
)

print("\nSQL reports saved successfully!")

connection.close()

