-- Databricks SQL
-- Capstone – Gold Aggregate for BI

-- Widgets or manual USE statements assumed
-- USE CATALOG main; USE main.training;

CREATE OR REPLACE VIEW ${catalog}.${schema}.cap_taxi_gold AS
SELECT
  date_trunc('day', pickup_ts) AS d,
  COUNT(*) AS trips,
  ROUND(AVG(fare_amount),2) AS avg_fare,
  ROUND(AVG(distance_km),2) AS avg_km
FROM ${catalog}.${schema}.cap_taxi_silver
GROUP BY 1;
