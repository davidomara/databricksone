# Databricks notebook source
# MAGIC %md
# MAGIC # Module 7 – Delta Live Tables (DLT) with Expectations
# MAGIC - Auto Loader (cloud files) → Bronze
# MAGIC - Transform to Silver with quality rules
# MAGIC
# MAGIC **Note:** Attach this notebook to a **DLT pipeline**, not a standard cluster.

import dlt
from pyspark.sql.functions import col

@dlt.table(name="taxi_bronze", comment="Raw taxi trips")
def taxi_bronze():
    return (spark.readStream.format("cloudFiles")
            .option("cloudFiles.format", "csv")
            .option("header", "true")
            .load("${INPUT_PATH}"))

@dlt.table(name="taxi_silver", comment="Cleaned taxi trips")
@dlt.expect("valid_distance", "distance_km > 0")
def taxi_silver():
    return dlt.read_stream("taxi_bronze").select(
        col("trip_id").cast("string"),
        col("pickup_ts").cast("timestamp"),
        col("dropoff_ts").cast("timestamp"),
        col("passenger_count").cast("int"),
        col("distance_km").cast("double"),
        col("fare_amount").cast("double")
    )
