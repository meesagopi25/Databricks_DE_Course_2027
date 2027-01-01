-- Databricks notebook source
-- MAGIC %md
-- MAGIC # 2.2 | 01 Check the shop tables
-- MAGIC **Goal:** make sure that Maya's three tables are there and have rows. This is the first task of the job.
-- MAGIC
-- MAGIC **Run first:** `02_create_shop_objects` from lesson 2.1. **Run on:** serverless compute.

-- COMMAND ----------

SELECT 'orders' AS table_name, COUNT(*) AS row_count FROM shop_dev.sales.orders
UNION ALL
SELECT 'clicks', COUNT(*) FROM shop_dev.sales.clicks
UNION ALL
SELECT 'logs', COUNT(*) FROM shop_dev.sales.logs;

-- COMMAND ----------

-- Stop the job here if there are no orders to report
-- If the check is fine, the result is null. If not, the job stops with an error
SELECT assert_true(COUNT(*) > 0, 'The orders table is empty') AS orders_ok
FROM shop_dev.sales.orders;
