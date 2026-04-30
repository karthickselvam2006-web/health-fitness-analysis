from pyspark.sql import SparkSession
from pyspark.sql.functions import col, trim

# 🔗 MySQL JDBC Driver Path
jdbc_driver = "C:/drivers/mysql-connector.jar"  # change to your .jar file path

# 🪄 Create Spark Session
spark = SparkSession.builder \
    .appName("HumanLifecycleDashboard") \
    .config("spark.jars", jdbc_driver) \
    .getOrCreate()

# 🔗 MySQL Connection Properties
mysql_url = "jdbc:mysql://localhost:3306/healthdb"
mysql_props = {
    "user": "root",
    "password": "root",
    "driver": "com.mysql.cj.jdbc.Driver"
}

# 📥 Read data from MySQL
df = spark.read.jdbc(url=mysql_url, table="person_data", properties=mysql_props)

print("🔷 Raw Data:")
df.show()

# 🧹 Clean data
df_clean = df.dropna()
df_clean = df_clean.filter(trim(col("name")) != "")

print("🔷 Clean Data:")
df_clean.show()

# 📤 Save cleaned data back to MySQL
df_clean.write.jdbc(
    url=mysql_url,
    table="your_clean_table",
    mode="overwrite",
    properties=mysql_props
)

print("✅ Cleaned data saved to MySQL as 'your_clean_table'")

spark.stop()
