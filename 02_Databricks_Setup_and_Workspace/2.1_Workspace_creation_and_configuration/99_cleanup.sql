-- Databricks notebook source
-- MAGIC %md
-- MAGIC # 2.1 | 99 Clean up
-- MAGIC **Warning:** this deletes the `shop_dev` catalog with everything in it. Later modules may use it, so run this only when you want to start again.
-- MAGIC Remove the group and the service principal in **Settings > Identity and access**.

-- COMMAND ----------

-- Remove the two dashes to run it
-- DROP CATALOG IF EXISTS shop_dev CASCADE;
