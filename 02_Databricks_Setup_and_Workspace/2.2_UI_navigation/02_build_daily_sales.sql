-- Databricks notebook source
-- MAGIC %md
-- MAGIC # 2.2 | 02 Build the daily sales table
-- MAGIC **Goal:** turn single orders into one row per day, for the nine o'clock report. This is the second task of the job.
-- MAGIC
-- MAGIC | Reads | Writes |
-- MAGIC |---|---|
-- MAGIC | `shop_dev.sales.orders` | `shop_dev.sales.daily_sales` |
-- MAGIC
-- MAGIC The notebook is safe to run again. After it has run, open the **Lineage** tab of `daily_sales` in the Catalog.

-- COMMAND ----------

CREATE OR REPLACE TABLE shop_dev.sales.daily_sales
COMMENT 'One row per day for the nine o''clock report'
AS
SELECT order_date,
       COUNT(*)                   AS order_count,
       SUM(quantity)              AS items_sold,
       SUM(quantity * unit_price) AS revenue
FROM shop_dev.sales.orders
GROUP BY order_date;

-- COMMAND ----------

SELECT * FROM shop_dev.sales.daily_sales ORDER BY order_date;
