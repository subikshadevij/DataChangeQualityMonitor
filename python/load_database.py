
import pandas as pd
import sqlite3

# Connect to SQLite database
connection = sqlite3.connect("data_quality.db")

# Load original snapshot
snapshot_1 = pd.read_csv("data/raw/311_snapshot_1.csv")

# Load test snapshot
snapshot_2 = pd.read_csv(
    "data/processed/311_snapshot_2_test.csv"
)

# Load data into SQL tables
snapshot_1.to_sql(
    "snapshot_1",
    connection,
    if_exists="replace",
    index=False
)

snapshot_2.to_sql(
    "snapshot_2",
    connection,
    if_exists="replace",
    index=False
)

print("Database created successfully!")

print("Snapshot 1 rows:", len(snapshot_1))
print("Snapshot 2 rows:", len(snapshot_2))

# Close connection
connection.close()
