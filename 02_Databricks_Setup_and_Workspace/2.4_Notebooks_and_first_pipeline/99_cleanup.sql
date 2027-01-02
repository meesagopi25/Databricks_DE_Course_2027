-- Databricks notebook source
-- MAGIC %md
-- MAGIC # 2.4 | 99 Clean up
-- MAGIC **Warning:** this deletes the lab's view, its table, and the volume with its files. Maya's tables from lesson 2.1 stay.

-- COMMAND ----------

-- Remove the two dashes in front of each line to run it
-- DROP VIEW IF EXISTS shop_dev.sales.revenue_by_product;
-- DROP TABLE IF EXISTS shop_dev.sales.orders_clean;
-- DROP VOLUME IF EXISTS shop_dev.sales.landing;
