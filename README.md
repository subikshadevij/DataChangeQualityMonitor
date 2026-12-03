# Data Change Detection & Quality Monitor

## Project Overview

This project analyses two snapshots of the NYC 311 Service Requests public dataset to identify changes between records and monitor data quality.

It uses Python, SQL and Power BI to compare datasets, detect added, deleted and modified records, validate data and present findings through an interactive dashboard.

## Objectives

- Identify newly added and deleted records.
- Detect changes in existing records.
- Perform data-quality and validation checks.
- Generate reports for further analysis.
- Visualise changes and data-quality findings using Power BI.

## Tools & Technologies

- **Python:** Pandas, NumPy, Requests
- **SQL:** SQLite
- **Data Visualisation:** Power BI Desktop
- **Data Source:** NYC Open Data – 311 Service Requests

## Project Workflow

1. Download two snapshots of the public dataset.
2. Inspect and analyse the datasets using Python.
3. Compare records using unique keys.
4. Identify added, deleted and modified records.
5. Load snapshots into SQLite.
6. Perform SQL-based comparison and analysis.
7. Run data-quality validation checks.
8. Export reports as CSV files.
9. Build a Power BI dashboard to present the results.

## Key Findings

### Snapshot Comparison

- Added records: 2
- Deleted records: 2
- Modified records: 3

**Note:** The original API snapshots were almost identical because they were downloaded close together. Controlled simulated changes were introduced in a separate test snapshot to verify that the comparison pipeline correctly identifies additions, deletions and modifications. These are test results, not actual NYC service-request changes.

### Data Quality Analysis

- Records analysed: 5,000
- Missing unique keys: 0
- Duplicate unique keys: 0
- Unexpected statuses: 0
- Invalid created dates: 0
- High-severity validation issues: 1

One record was identified where the closing date was two seconds earlier than the creation date.

This issue was detected in the original public dataset.

## Dashboard

The Power BI dashboard presents:
- Added, deleted and modified record counts.
- Missing values by column.
- Modified records by previous value.
- Added versus deleted records.
- Total records checked and validation issue counts.
- Detailed validation issues and severity.

## Project Structure

```text
DataChangeQualityMonitor/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── python/
├── sql/
├── reports/
│   └── DataChangeQualityMonitor.pbix
│
├── screenshots/
└── README.md
```

## Learning Outcomes

- Working with real-world public datasets.
- Comparing datasets using unique identifiers.
- Performing data validation and quality checks.
- Using Python and SQL for data analysis.
- Building an interactive Power BI dashboard.
- Generating structured reports for analysis.

## Data Source

NYC Open Data – 311 Service Requests

https://data.cityofnewyork.us/resource/erm2-nwe9.json

---

**Project:** Data Change Detection & Quality Monitor  
**Status:** Completed