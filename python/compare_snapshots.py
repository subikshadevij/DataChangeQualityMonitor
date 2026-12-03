
import pandas as pd

# Load both snapshots
old_df = pd.read_csv("data/raw/311_snapshot_1.csv")
new_df = pd.read_csv("data/processed/311_snapshot_2_test.csv")

# Set unique_key as identifier
old_df = old_df.set_index("unique_key")
new_df = new_df.set_index("unique_key")

# Identify record changes
old_keys = set(old_df.index)
new_keys = set(new_df.index)

added_keys = new_keys - old_keys
deleted_keys = old_keys - new_keys
common_keys = old_keys & new_keys

# Extract added and deleted records
added_records = new_df.loc[list(added_keys)].reset_index()
deleted_records = old_df.loc[list(deleted_keys)].reset_index()

# Identify modifications with old and new values
modified_records = []

for key in common_keys:

    old_record = old_df.loc[key]
    new_record = new_df.loc[key]

    for column in old_df.columns:

        old_value = old_record[column]
        new_value = new_record[column]

        if pd.isna(old_value) and pd.isna(new_value):
            continue

        if old_value != new_value:

            modified_records.append({
                "unique_key": key,
                "column_name": column,
                "old_value": old_value,
                "new_value": new_value
            })

# Convert modifications into DataFrame
modified_df = pd.DataFrame(modified_records)

# Save reports
added_records.to_csv(
    "data/processed/added_records.csv", index=False
)

deleted_records.to_csv(
    "data/processed/deleted_records.csv", index=False
)

modified_df.to_csv(
    "data/processed/modified_records.csv", index=False
)

# Display summary
print("DATA CHANGE REPORT")
print("-------------------")

print("Added records:", len(added_records))
print("Deleted records:", len(deleted_records))
print("Modified records:", modified_df["unique_key"].nunique())

print("\nMODIFIED VALUE DETAILS")
print(modified_df.to_string(index=False))

print("\nAll reports generated successfully!")
