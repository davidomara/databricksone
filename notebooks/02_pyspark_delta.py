# Databricks notebook source
# MAGIC %md
# MAGIC # Module 2 – PySpark & Delta Basics
# MAGIC * Read CSV → Bronze Delta
# MAGIC * Transform → Silver
# MAGIC * Time travel demo

# COMMAND ----------

from pyspark.sql import functions as F

catalog = dbutils.widgets.get("catalog") if "catalog" in [w.name for w in dbutils.widgets.get()] else "main"
schema  = dbutils.widgets.get("schema") if "schema" in [w.name for w in dbutils.widgets.get()] else "training"

spark.sql(f"USE CATALOG {catalog}")
spark.sql(f"USE {catalog}.{schema}")

# Paths (adjust if using external cloud storage)
src_csv = "dbfs:/FileStore/databricks-101/nyc_taxi_trips.csv"
bronze_tbl = f"{catalog}.{schema}.nyc_taxi_bronze"
silver_tbl = f"{catalog}.{schema}.nyc_taxi_silver"

# COMMAND ----------

# Load CSV to DataFrame (if file is uploaded to DBFS as above)
df = (spark.read.option("header","true").option("inferSchema","true").csv(src_csv))

display(df.limit(5))

# COMMAND ----------

# Write to Bronze as Delta
(df
 .withColumn("ingest_ts", F.current_timestamp())
 .write.mode("overwrite").format("delta").saveAsTable(bronze_tbl))

spark.sql(f"OPTIMIZE {bronze_tbl} ZORDER BY (pickup_ts)")

# COMMAND ----------

# Simple transform → Silver
bronze = spark.table(bronze_tbl)
silver = (bronze
          .withColumn("trip_minutes", (F.col("dropoff_ts").cast("long") - F.col("pickup_ts").cast("long"))/60.0)
          .withColumn("speed_kmh", (F.col("distance_km") / (F.col("trip_minutes")/60.0)))
          .filter(F.col("distance_km") > 0)
         )

silver.write.mode("overwrite").format("delta").saveAsTable(silver_tbl)

# COMMAND ----------

# Time travel
history = spark.sql(f"DESCRIBE HISTORY {silver_tbl}")
display(history)

# COMMAND ----------

# Query
display(spark.sql(f"""
SELECT
  date_trunc('day', pickup_ts) AS d,
  round(avg(speed_kmh),2) AS avg_speed_kmh,
  round(avg(fare_amount),2) AS avg_fare
FROM {silver_tbl}
GROUP BY 1
ORDER BY 1
"""))
