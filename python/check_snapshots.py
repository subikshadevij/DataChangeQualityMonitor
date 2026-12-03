import pandas as pd

snapshot_1 = pd.read_csv("data/raw/311_snapshot_1.csv")
snapshot_2 = pd.read_csv("data/raw/311_snapshot_2.csv")

print("SNAPSHOT COMPARISON")

print("Snapshot 1 records:", len(snapshot_1))
print("Snapshot 2 records:", len(snapshot_2))

print("\nRECORDS PRESENT IN BOTH")

common_records = set(snapshot_1["unique_key"]) & set(snapshot_2["unique_key"])
print("Common records:", len(common_records))

print("\nNEW RECORDS IN SNAPSHOT 2")

new_records = set(snapshot_2["unique_key"]) - set(snapshot_1["unique_key"])
print("New records:", len(new_records))

print("\nRECORDS MISSING FROM SNAPSHOT 2")

missing_records = set(snapshot_1["unique_key"]) - set(snapshot_2["unique_key"])
print("Missing records:", len(missing_records))