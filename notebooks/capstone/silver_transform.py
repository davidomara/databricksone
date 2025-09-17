# Databricks notebook source
# MAGIC %md
# MAGIC ## Capstone – Silver Transform

from pyspark.sql import functions as F
dbutils.widgets.text("bronze_tbl", "main.training.cap_taxi_bronze", "Bronze Table")
dbutils.widgets.text("silver_tbl", "main.training.cap_taxi_silver", "Silver Table")

bronze_tbl = dbutils.widgets.get("bronze_tbl")
silver_tbl = dbutils.widgets.get("silver_tbl")

bronze = spark.table(bronze_tbl)
silver = (bronze
          .filter("distance_km > 0 and fare_amount > 0")
          .withColumn("trip_minutes", (F.col("dropoff_ts").cast("long") - F.col("pickup_ts").cast("long"))/60.0)
         )

silver.write.mode("overwrite").format("delta").saveAsTable(silver_tbl)
print(f"Wrote {silver_tbl}")
