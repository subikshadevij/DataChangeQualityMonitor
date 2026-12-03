
import pandas as pd

# Load original dataset
df = pd.read_csv("data/raw/311_snapshot_1.csv")

print("DATA QUALITY REPORT")
print("-------------------")

# 1. Dataset overview
total_records = len(df)

print("\nDATASET OVERVIEW")
print("Total records:", total_records)
print("Total columns:", len(df.columns))

# 2. Missing value analysis
missing_count = df.isnull().sum()

missing_report = pd.DataFrame({
    "column_name": missing_count.index,
    "missing_count": missing_count.values,
    "missing_percentage": (
        missing_count.values / total_records * 100
    )
})

missing_report = missing_report.sort_values(
    by="missing_percentage",
    ascending=False
)

missing_report.to_csv(
    "data/processed/missing_values_report.csv",
    index=False
)

print("\nMISSING VALUE ANALYSIS")
print(missing_report.to_string(index=False))

# 3. Identify context-dependent missing values
context_fields = [
    "closed_date",
    "taxi_pick_up_location",
    "taxi_company_borough",
    "vehicle_type",
    "facility_type",
    "bridge_highway_name",
    "bridge_highway_direction",
    "bridge_highway_segment",
    "road_ramp",
    "landmark",
    "intersection_street_1",
    "intersection_street_2",
    "cross_street_1",
    "cross_street_2",
    "descriptor_2",
    "due_date"
]

classification = []

for column in df.columns:

    count = df[column].isnull().sum()

    if count == 0:
        continue

    if column == "closed_date":

        closed_missing = (
            df["closed_date"].isnull() &
            (df["status"] == "Closed")
        ).sum()

        open_missing = (
            df["closed_date"].isnull() &
            (df["status"] != "Closed")
        ).sum()

        explanation = (
            f"{open_missing} missing for non-closed records; "
            f"{closed_missing} missing for closed records"
        )

    elif column in context_fields:

        explanation = (
            "Context-dependent field; check complaint applicability"
        )

    else:

        explanation = (
            "Needs review; investigate why values are missing"
        )

    classification.append({
        "column_name": column,
        "missing_count": count,
        "missing_percentage": round(
            count / total_records * 100, 2
        ),
        "interpretation": explanation
    })

classification_df = pd.DataFrame(classification)

classification_df.to_csv(
    "data/processed/missing_value_classification.csv",
    index=False
)

# 4. Prepare validation issues
validation_issues = []

def add_issue(index, column, issue, severity="High"):

    validation_issues.append({
        "record_index": index,
        "column_name": column,
        "issue": issue,
        "severity": severity
    })

# 5. Missing unique keys
missing_keys = df["unique_key"].isnull()

for index in df[missing_keys].index:
    add_issue(index, "unique_key", "Missing unique key")

# 6. Duplicate unique keys
duplicate_keys = (
    df["unique_key"].notnull() &
    df["unique_key"].duplicated(keep=False)
)

for index in df[duplicate_keys].index:
    add_issue(index, "unique_key", "Duplicate unique key")

# 7. Validate status values
valid_statuses = [
    "Open",
    "In Progress",
    "Closed",
    "Assigned"
]

invalid_statuses = ~df["status"].isin(valid_statuses)

for index in df[invalid_statuses].index:
    add_issue(index, "status", "Unexpected or missing status")

# 8. Validate created dates
created_dates = pd.to_datetime(
    df["created_date"],
    errors="coerce",
    utc=True
)

invalid_created = created_dates.isnull()

for index in df[invalid_created].index:
    add_issue(index, "created_date", "Missing or invalid created date")

# 9. Validate closed dates
closed_dates = pd.to_datetime(
    df["closed_date"],
    errors="coerce",
    utc=True
)

# Closed complaints without a closing date
missing_closed_date = (
    df["status"].eq("Closed") &
    df["closed_date"].isnull()
)

for index in df[missing_closed_date].index:
    add_issue(
        index,
        "closed_date",
        "Closed complaint has no closing date"
    )

# Invalid closing date format
invalid_closed_date = (
    df["closed_date"].notnull() &
    closed_dates.isnull()
)

for index in df[invalid_closed_date].index:
    add_issue(index, "closed_date", "Invalid closing date")

# Closing date earlier than creation date
date_mismatch = (
    created_dates.notnull() &
    closed_dates.notnull() &
    (closed_dates < created_dates)
)

for index in df[date_mismatch].index:
    add_issue(
        index,
        "closed_date",
        "Closing date is earlier than creation date"
    )
print("\nDATE MISMATCH DETAILS")

print(
    df.loc[
        date_mismatch,
        ["unique_key", "status", "created_date", "closed_date"]
    ].to_string(index=False)
)

# 10. Validate coordinates
latitude = pd.to_numeric(
    df["latitude"],
    errors="coerce"
)

longitude = pd.to_numeric(
    df["longitude"],
    errors="coerce"
)

invalid_latitude = (
    latitude.notnull() &
    ~latitude.between(-90, 90)
)

invalid_longitude = (
    longitude.notnull() &
    ~longitude.between(-180, 180)
)

for index in df[invalid_latitude].index:
    add_issue(index, "latitude", "Latitude outside valid range")

for index in df[invalid_longitude].index:
    add_issue(index, "longitude", "Longitude outside valid range")

# One coordinate missing while the other is present
one_coordinate_missing = (
    latitude.isnull() != longitude.isnull()
)

for index in df[one_coordinate_missing].index:
    add_issue(
        index,
        "coordinates",
        "Only one coordinate is available",
        "Medium"
    )

# 11. Save validation issues
issues_df = pd.DataFrame(
    validation_issues,
    columns=[
        "record_index",
        "column_name",
        "issue",
        "severity"
    ]
)

issues_df.to_csv(
    "data/processed/validation_issues.csv",
    index=False
)

# 12. Create quality summary
summary = {
    "Total records": total_records,
    "Missing unique keys": int(missing_keys.sum()),
    "Duplicate unique keys": int(duplicate_keys.sum()),
    "Unexpected or missing statuses": int(invalid_statuses.sum()),
    "Invalid created dates": int(invalid_created.sum()),
    "Closed complaints missing closing date": int(
        missing_closed_date.sum()
    ),
    "Invalid closing dates": int(invalid_closed_date.sum()),
    "Dates before creation date": int(date_mismatch.sum()),
    "Invalid latitude": int(invalid_latitude.sum()),
    "Invalid longitude": int(invalid_longitude.sum()),
    "Coordinate mismatches": int(one_coordinate_missing.sum()),
    "Total validation issues": len(issues_df)
}

summary_df = pd.DataFrame(
    list(summary.items()),
    columns=["Metric", "Value"]
)

summary_df.to_csv(
    "data/processed/quality_summary.csv",
    index=False
)

# 13. Display final results
print("\nVALIDATION RESULTS")

for metric, value in summary.items():
    print(metric + ":", value)

print("\nReports generated successfully!")

print("\nDATE MISMATCH DETAILS")

print(df.loc[
    date_mismatch,
    ["unique_key", "status", "created_date", "closed_date"]
].to_string(index=False))
