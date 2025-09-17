# Databricks notebook source
# MAGIC %md
# MAGIC # Module 1 – Lakehouse & Workspace Tour
# MAGIC - Notebooks, Repos
# MAGIC - Clusters vs SQL Warehouses
# MAGIC - Unity Catalog objects (catalog.schema.table)
# MAGIC - Widgets & secrets demo

# COMMAND ----------

# MAGIC %python
dbutils.widgets.text("catalog", "main", "Unity Catalog")
dbutils.widgets.text("schema", "training", "Schema")
catalog = dbutils.widgets.get("catalog")
schema  = dbutils.widgets.get("schema")
print(f"Using {catalog}.{schema}")

# COMMAND ----------

# MAGIC %sql
-- Create schema if not exists (UC)
CREATE CATALOG IF NOT EXISTS ${catalog};
CREATE SCHEMA IF NOT EXISTS ${catalog}.${schema};

-- Verify current
USE CATALOG ${catalog};
USE ${catalog}.${schema};
SELECT current_catalog(), current_schema();
