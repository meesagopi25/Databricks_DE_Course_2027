-- Databricks notebook source
-- MAGIC %md
-- MAGIC # 2.2 | 04 Practice
-- MAGIC 1. **Search:** press **Ctrl + P** (**Cmd + P** on a Mac) and find the `clicks` table without using the menu.
-- MAGIC 2. **Catalog:** open `shop_dev.sales.logs`. Which columns does it have, and who owns it?
-- MAGIC 3. **SQL Editor:** write a query that counts the clicks for each page. Save it as `clicks_per_page`.
-- MAGIC 4. **Query History:** find the query that you just ran. How long did it take?
-- MAGIC 5. **Jobs & Pipelines:** create a job called `shop_dev_daily_sales` with two tasks. The first runs `01_check_shop_tables`, the second runs `02_build_daily_sales`. Click **Run now** and open the run.

-- COMMAND ----------

-- Exercise 3: try your query here first, if you like


-- COMMAND ----------

-- MAGIC %md
-- MAGIC ### Solution for exercise 3
-- MAGIC ```sql
-- MAGIC SELECT page, COUNT(*) AS click_count
-- MAGIC FROM shop_dev.sales.clicks
-- MAGIC GROUP BY page
-- MAGIC ORDER BY click_count DESC;
-- MAGIC ```
-- MAGIC `home` has 2 clicks, `search` and `offers` have 1 each.
