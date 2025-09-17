# Databricks 101 – 2‑Day Developer Workshop

**Dates:** (fill in)  
**Cloud:** AWS/Azure/GCP (works on any)  
**Last generated:** 2025-09-17T08:51:47.648636Z

## Structure
- Day 1: Lakehouse, PySpark/Delta, Unity Catalog, Jobs
- Day 2: Auto Loader/Streaming, DLT, MLflow, Performance, Capstone

## How to import
1. In Databricks, create a Repo and sync this folder, **or** import the `notebooks/` files directly.
2. Create a small **all-purpose cluster** and a **SQL Warehouse**.
3. If Unity Catalog is enabled, set the target catalog + schema in `resources/sql/01_uc_setup.sql` and run it first.
4. Upload `resources/data/*.csv` to a cloud storage path or use DBFS; update paths in notebooks if needed.

## Datasets
Tiny synthetic samples are provided:
- `nyc_taxi_trips.csv` – trip_id, pickup/dropoff timestamps, passenger_count, distance_km, fare_amount
- `retail_orders.csv` – order_id, customer_id, ts, item_count, subtotal

## Capstone
Build a mini lakehouse:
- Bronze (ingest) → Silver (clean/transform) → Gold (BI aggregate)
- Add permissions with UC, expectations with DLT or SQL constraints
- Orchestrate with a multi-task Job (JSON template in `workflows/job_template.json`)
- Optional streaming with Auto Loader (see `notebooks/07_dlt_pipeline.py`)

## Folder map
```
databricks-101-2day/
  notebooks/
    01_intro_workspace.py
    02_pyspark_delta.py
    03_unity_catalog.sql
    04_jobs_and_workflows.py
    05_perf_cost.py
    06_mlflow_quickstart.py
    07_dlt_pipeline.py
    capstone/
      bronze_ingest.py
      silver_transform.py
      gold_aggregate.sql
  resources/
    data/
      nyc_taxi_trips.csv
      retail_orders.csv
    sql/
      01_uc_setup.sql
      02_demo_tables.sql
  workflows/
    job_template.json
    dlt_pipeline.json
  README.md
```
