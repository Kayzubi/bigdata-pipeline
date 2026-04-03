# spark_job.py - Basic PySpark job for the Big Data Pipeline project

from pyspark.sql import SparkSession

# Create a Spark session
spark = SparkSession.builder.appName("BigDataPipeline").getOrCreate()

# Sample data
data = [("Alice", 34), ("Bob", 45), ("Charlie", 29)]
columns = ["Name", "Age"]

# Create a DataFrame
df = spark.createDataFrame(data, columns)

# Show the DataFrame
df.show()

# Compute average age
avg_age = df.agg({"Age": "avg"}).collect()[0][0]
print(f"Average age: {avg_age}")

# Stop Spark
spark.stop()
