
import requests
import pandas as pd

url = "https://data.cityofnewyork.us/resource/erm2-nwe9.json"

params = {
    "$limit": 5000,
    "$order": "created_date DESC, unique_key DESC"
}

response = requests.get(url, params=params, timeout=60)

response.raise_for_status()

data = response.json()

df = pd.DataFrame(data)

output_path = "data/raw/311_snapshot_2.csv"

df.to_csv(output_path, index=False)

print("Second snapshot downloaded successfully!")
print("Total records:", len(df))
print("Total columns:", len(df.columns))
