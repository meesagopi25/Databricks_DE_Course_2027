-- Databricks notebook source
-- MAGIC %md
-- MAGIC # 2.1 | 01 Check the workspace
-- MAGIC **Goal:** find out where you are, and whether you are an admin, before you build anything.
-- MAGIC **Run on:** serverless compute (the only kind in the Free Edition).

-- COMMAND ----------

-- Where am I, and am I a workspace admin?
SELECT current_metastore() AS metastore,
       current_catalog()   AS catalog_name,
       current_schema()    AS schema_name,
       is_member('admins') AS i_am_admin;

-- COMMAND ----------

-- Databricks comes with sample data. What is in it?
SHOW SCHEMAS IN samples;
