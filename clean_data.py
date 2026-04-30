from pyspark.sql import SparkSession
from pyspark.sql.functions import col, trim

# Start Spark
spark = SparkSession.builder \
    .appName("Clean Human Lifecycle Data") \
    .getOrCreate()

# Read raw CSV
df = spark.read.csv("raw_person_data.csv", header=True, inferSchema=True)

print("✅ Raw data:")
df.show(10)

# Remove NULL rows
df_clean = df.dropna()

# Remove empty strings in occupation & bmi_category
df_clean = df_clean.filter(
    (trim(col("occupation")) != "") &
    (trim(col("bmi_category")) != "")
)

print("✅ Cleaned data:")
df_clean.show(5)

# Save cleaned data
df_clean.toPandas().to_csv("clean_person_data.csv", index=False)
print("✅ Cleaned data saved to clean_person_data.csv")

spark.stop()
