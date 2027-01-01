-- Databricks notebook source
-- MAGIC %md
-- MAGIC # 2.1 | 02 Create Maya's shop
-- MAGIC **Goal:** create one catalog, one schema and three small tables for orders, clicks and logs.
-- MAGIC
-- MAGIC | Object | Name | Rule |
-- MAGIC |---|---|---|
-- MAGIC | Catalog | `shop_dev` | company + environment |
-- MAGIC | Schema | `sales` | business area |
-- MAGIC | Tables | `orders`, `clicks`, `logs` | plural, lower case |
-- MAGIC
-- MAGIC All rows are made-up sample data. The notebook is safe to run again.

-- COMMAND ----------

CREATE CATALOG IF NOT EXISTS shop_dev COMMENT 'Course example: development catalog of an online store';
CREATE SCHEMA IF NOT EXISTS shop_dev.sales COMMENT 'Orders, clicks and logs';

-- COMMAND ----------

CREATE OR REPLACE TABLE shop_dev.sales.orders AS
SELECT * FROM VALUES
  (1001, 'C01', 'shoes', 2, 59.90, DATE'2027-01-04'),
  (1002, 'C02', 'bag',   1, 35.00, DATE'2027-01-04'),
  (1003, 'C03', 'hat',   3, 12.50, DATE'2027-01-05'),
  (1004, 'C01', 'bag',   1, 35.00, DATE'2027-01-05')
AS t(order_id, customer_id, product, quantity, unit_price, order_date);

CREATE OR REPLACE TABLE shop_dev.sales.clicks AS
SELECT * FROM VALUES
  (1, 'C01', 'shoes', 'home',   TIMESTAMP'2027-01-04 08:58:10'),
  (2, 'C02', 'bag',   'search', TIMESTAMP'2027-01-04 09:03:42'),
  (3, 'C03', 'shoes', 'offers', TIMESTAMP'2027-01-05 10:15:05'),
  (4, 'C03', 'hat',   'home',   TIMESTAMP'2027-01-05 10:16:31')
AS t(click_id, customer_id, product, page, clicked_at);

CREATE OR REPLACE TABLE shop_dev.sales.logs AS
SELECT * FROM VALUES
  (1, 'INFO',  'Checkout started',  TIMESTAMP'2027-01-04 09:00:01'),
  (2, 'ERROR', 'Payment timed out', TIMESTAMP'2027-01-04 09:04:00'),
  (3, 'INFO',  'Order placed',      TIMESTAMP'2027-01-05 10:18:20')
AS t(log_id, level, message, logged_at);

-- COMMAND ----------

SHOW TABLES IN shop_dev.sales;
