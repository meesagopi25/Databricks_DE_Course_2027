-- Databricks notebook source
-- MAGIC %md
-- MAGIC # 2.4 | 02 Create the landing volume
-- MAGIC **Goal:** make a place for files. A volume holds files, a table holds rows.
-- MAGIC
-- MAGIC **Next:** upload `data/orders_2027-01-06.csv` into the volume. In the Catalog, open `shop_dev` > `sales` > `landing` and click **Upload to this volume**.

-- COMMAND ----------

CREATE VOLUME IF NOT EXISTS shop_dev.sales.landing
COMMENT 'Order files, exactly as they arrive';

-- COMMAND ----------

SHOW VOLUMES IN shop_dev.sales;
