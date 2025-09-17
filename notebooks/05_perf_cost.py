# Databricks notebook source
# MAGIC %md
# MAGIC # Module 5 – Performance & Cost Hygiene
# MAGIC - Small files, partitioning, Z-Order
# MAGIC - Caching & AQE
# MAGIC - Warehouse vs All-purpose

# COMMAND ----------

from pyspark.sql import functions as F

dbutils.widgets.text("table", "main.training.nyc_taxi_silver", "Table")
tbl = dbutils.widgets.get("table")

spark.sql(f"ANALYZE TABLE {tbl} COMPUTE STATISTICS")
display(spark.sql(f"DESCRIBE DETAIL {tbl}"))

# Example: detect skew (toy)
df = spark.table(tbl)
skew = df.groupBy("passenger_count").count().orderBy(F.desc("count"))
display(skew)
