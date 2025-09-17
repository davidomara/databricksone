# Databricks notebook source
# MAGIC %md
# MAGIC # Module 4 – Jobs & Workflows
# MAGIC - Build a multi-task Job (SQL + Notebook)
# MAGIC - Pass parameters via widgets
# MAGIC - Alerts (UI)

# COMMAND ----------

# Example task logic
dbutils.widgets.text("silver_table", "main.training.nyc_taxi_silver", "Silver table")
silver_table = dbutils.widgets.get("silver_table")

df = spark.table(silver_table)
agg = df.groupBy("passenger_count").avg("fare_amount").withColumnRenamed("avg(fare_amount)", "avg_fare")
display(agg.orderBy("passenger_count"))
