import pandas as pd

# Load the original snapshot
df = pd.read_csv("data/raw/311_snapshot_1.csv")

# Create a separate test copy
test_df = df.copy()

# 1. Simulate 3 modified records
for i in range(3):
    test_df.loc[i, "descriptor"] = "SIMULATED UPDATE"

# 2. Simulate 2 deleted records
test_df = test_df.drop(index=[3, 4])

# 3. Simulate 2 new records
new_records = df.iloc[[5, 6]].copy()

new_records["unique_key"] = [
    df["unique_key"].max() + 1,
    df["unique_key"].max() + 2
]

new_records["descriptor"] = "SIMULATED NEW RECORD"

# Add the new records
test_df = pd.concat(
    [test_df, new_records],
    ignore_index=True
)

# Save separately in processed folder
test_df.to_csv(
    "data/processed/311_snapshot_2_test.csv",
    index=False
)

print("Test snapshot created successfully!")
print("Total records:", len(test_df))