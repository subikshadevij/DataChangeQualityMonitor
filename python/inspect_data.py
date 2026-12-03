
import pandas as pd

df = pd.read_csv("data/raw/311_snapshot_1.csv")

print("\nFIRST 5 RECORDS")
print(df.head())

print("\nDATASET INFORMATION")
print(df.info())

print("\nDATASET SHAPE")
print(df.shape)

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nMISSING VALUE PERCENTAGE")

missing_percentage = (df.isnull().sum() / len(df)) * 100

print(missing_percentage.sort_values(ascending=False))

print("\nMISSING VALUE PERCENTAGE")

missing_percentage = (df.isnull().sum() / len(df)) * 100

print(missing_percentage.sort_values(ascending=False).round(2).to_string())


print("\nDUPLICATE CHECK")

duplicate_count = df["unique_key"].duplicated().sum()

print("Duplicate unique keys:", duplicate_count)

print("Total unique keys:", df["unique_key"].nunique())

print("Total records:", len(df))
