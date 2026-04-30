import mysql.connector
import pandas as pd

# MySQL connection settings
config = {
    'host': 'localhost',
    'user': 'root',
    'password': 'root',
    'database': 'healthdb'
}

# Connect to MySQL
conn = mysql.connector.connect(**config)
print("✅ Connected to MySQL")

# Read table into Pandas DataFrame
query = "SELECT * FROM person_data"
df = pd.read_sql(query, conn)

print("✅ Data loaded:")
print(df.head())

# Save raw data to CSV
df.to_csv("raw_person_data.csv", index=False)
print("✅ Raw data saved to raw_person_data.csv")

conn.close()
