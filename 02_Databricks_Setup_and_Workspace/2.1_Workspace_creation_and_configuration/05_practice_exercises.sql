-- Databricks notebook source
-- MAGIC %md
-- MAGIC # 2.1 | 05 Practice
-- MAGIC 1. In **Settings > Identity and access**, create a second group called `data_analysts`.
-- MAGIC 2. Let `data_analysts` read only the `orders` table. Use the cell below.
-- MAGIC 3. Check your work with `SHOW GRANTS`.
-- MAGIC 4. Think: which identity should run the nine o'clock report, and why?

-- COMMAND ----------

-- Exercise 2: your code here


-- COMMAND ----------

-- MAGIC %md
-- MAGIC ### Solution
-- MAGIC ```sql
-- MAGIC GRANT USE CATALOG ON CATALOG shop_dev              TO `data_analysts`;
-- MAGIC GRANT USE SCHEMA  ON SCHEMA  shop_dev.sales        TO `data_analysts`;
-- MAGIC GRANT SELECT      ON TABLE   shop_dev.sales.orders TO `data_analysts`;
-- MAGIC SHOW GRANTS ON TABLE shop_dev.sales.orders;
-- MAGIC ```
-- MAGIC **Exercise 4:** the service principal `orders-pipeline`. The report keeps running when a person changes teams.
