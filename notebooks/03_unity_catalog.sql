-- Databricks SQL
-- Module 3 – Unity Catalog & Governance

-- Set your catalog/schema via widgets or manual USE statements
-- USE CATALOG main;
-- USE main.training;

-- Create roles via groups in your IdP; demo with GRANTs
CREATE TABLE IF NOT EXISTS ${catalog}.${schema}.permissions_demo (id INT, note STRING);

-- Least-privilege examples
GRANT SELECT ON TABLE ${catalog}.${schema}.permissions_demo TO `data-readers`;
GRANT SELECT, MODIFY ON TABLE ${catalog}.${schema}.permissions_demo TO `data-writers`;

-- Lineage: run some reads/writes, then open Data Lineage in UI to visualize.
