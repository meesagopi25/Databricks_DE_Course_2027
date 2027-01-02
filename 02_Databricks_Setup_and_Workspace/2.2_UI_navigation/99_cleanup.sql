-- Databricks notebook source
-- MAGIC %md
-- MAGIC # 2.2 | 99 Clean up
-- MAGIC **Warning:** this deletes the `daily_sales` table. The job builds it again when it runs.
-- MAGIC Delete the job in **Jobs & Pipelines**, and the saved queries in your **Home** folder.

-- COMMAND ----------

-- Remove the two dashes to run it
-- DROP TABLE IF EXISTS shop_dev.sales.daily_sales;
