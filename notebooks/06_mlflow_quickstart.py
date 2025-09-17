# Databricks notebook source
# MAGIC %md
# MAGIC # Module 6 – MLflow Quickstart
# MAGIC - Log params/metrics
# MAGIC - Register a model
# MAGIC - Load the model for batch scoring

# COMMAND ----------

import mlflow
import sklearn.linear_model as lm
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

tbl = "main.training.nyc_taxi_silver"
pdf = spark.table(tbl).select("distance_km","trip_minutes","fare_amount").dropna().toPandas()

X = pdf[["distance_km","trip_minutes"]]
y = pdf["fare_amount"]
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=42)

with mlflow.start_run():
    model = lm.LinearRegression()
    model.fit(Xtr, ytr)
    preds = model.predict(Xte)
    mae = mean_absolute_error(yte, preds)
    mlflow.log_metric("mae", float(mae))
    mlflow.sklearn.log_model(model, "model", registered_model_name="demo_taxi_fare_model")

print("Logged model; check MLflow UI.")
