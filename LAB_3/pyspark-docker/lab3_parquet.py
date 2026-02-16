from pyspark.sql import SparkSession
from pyspark.sql.functions import avg
import time

# Create Spark Session
spark = SparkSession.builder.appName("Lab3_Parquet_Workflow").getOrCreate()

print("\n========== STEP 1: READ CSV ==========")

csv_df = spark.read.csv("marksheet.csv", header=True, inferSchema=True)
csv_df.printSchema()
csv_df.show(5)

print("\n========== STEP 2: WRITE TO PARQUET ==========")

csv_df.write.mode("overwrite").parquet("marksheet_parquet")
print("Parquet file created successfully.")

print("\n========== STEP 3: READ PARQUET ==========")

parquet_df = spark.read.parquet("marksheet_parquet")
parquet_df.printSchema()
parquet_df.show(5)

print("\n========== STEP 4: CREATE PARTITIONED PARQUET (by Section) ==========")

csv_df.write.mode("overwrite") \
    .partitionBy("Section") \
    .parquet("marksheet_partitioned")

print("Partitioned Parquet created successfully.")

print("\n========== STEP 5: ANALYTICAL QUERIES ==========")

print("Average Science Marks per Section:")
parquet_df.groupBy("Section") \
    .agg(avg("Science").alias("Avg_Science")) \
    .show()

print("Top 5 Students in Maths:")
parquet_df.orderBy(parquet_df.Maths.desc()).select(
    "Name", "Section", "Maths"
).show(5)

print("Subject-wise Overall Averages:")
parquet_df.select(
    avg("Science").alias("Avg_Science"),
    avg("English").alias("Avg_English"),
    avg("History").alias("Avg_History"),
    avg("Maths").alias("Avg_Maths")
).show()

print("\n========== STEP 6: SQL QUERIES ==========")

parquet_df.createOrReplaceTempView("marks")

spark.sql("""
SELECT Section,
       AVG(Science) AS Avg_Science,
       AVG(Maths) AS Avg_Maths
FROM marks
GROUP BY Section
""").show()

print("\n========== STEP 7: PERFORMANCE COMPARISON ==========")

# CSV timing
start = time.time()
csv_perf = spark.read.csv("marksheet.csv", header=True, inferSchema=True)
csv_perf.groupBy("Section").count().show()
csv_time = time.time() - start
print("CSV Execution Time:", csv_time)

# Parquet timing
start = time.time()
parquet_perf = spark.read.parquet("marksheet_parquet")
parquet_perf.groupBy("Section").count().show()
parquet_time = time.time() - start
print("Parquet Execution Time:", parquet_time)

print("\n========== DONE ==========")

spark.stop()
