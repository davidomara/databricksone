-- Create a working catalog & schema (edit names as needed)
CREATE CATALOG IF NOT EXISTS ${catalog};
CREATE SCHEMA IF NOT EXISTS ${catalog}.${schema};
USE CATALOG ${catalog};
USE ${catalog}.${schema};
