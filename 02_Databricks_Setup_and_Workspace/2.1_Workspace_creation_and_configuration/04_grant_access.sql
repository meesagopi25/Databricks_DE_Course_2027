-- Databricks notebook source
-- MAGIC %md
-- MAGIC # 2.1 | 04 Give the group access to the data
-- MAGIC **Goal:** grant to the group once. Every member gets it.
-- MAGIC **Run first:** `02_create_shop_objects` and the group `data_engineers` (video demo or `03_create_identities`).

-- COMMAND ----------

-- To read a table, a group needs all three: the catalog, the schema and the table
GRANT USE CATALOG ON CATALOG shop_dev       TO `data_engineers`;
GRANT USE SCHEMA  ON SCHEMA  shop_dev.sales TO `data_engineers`;
GRANT SELECT      ON SCHEMA  shop_dev.sales TO `data_engineers`;

-- COMMAND ----------

SHOW GRANTS ON SCHEMA shop_dev.sales;
