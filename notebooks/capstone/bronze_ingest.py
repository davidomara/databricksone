# Databricks notebook source
# MAGIC %md
# MAGIC ## Capstone – Bronze Ingest
# MAGIC Ingest CSV to Delta Bronze.

from pyspark.sql import functions as F
dbutils.widgets.text("src_csv", "dbfs:/FileStore/databricks-101/nyc_taxi_trips.csv", "Source CSV")
dbutils.widgets.text("bronze_tbl", "main.training.cap_taxi_bronze", "Bronze Table")

src = dbutils.widgets.get("src_csv")
bronze_tbl = dbutils.widgets.get("bronze_tbl")

df = (spark.read.option("header","true").option("inferSchema","true").csv(src)
      .withColumn("ingest_ts", F.current_timestamp()))
df.write.mode("overwrite").format("delta").saveAsTable(bronze_tbl)
print(f"Wrote {bronze_tbl}")
