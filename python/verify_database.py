import sqlite3

connection = sqlite3.connect("data_quality.db")

cursor = connection.cursor()

# Check table names
cursor.execute("""
SELECT name
FROM sqlite_master
WHERE type = 'table';
""")

tables = cursor.fetchall()

print("DATABASE TABLES")
print(tables)

# Check record counts
for table in ["snapshot_1", "snapshot_2"]:

    cursor.execute(f"SELECT COUNT(*) FROM {table}")

    count = cursor.fetchone()[0]

    print(table, "records:", count)

connection.close()