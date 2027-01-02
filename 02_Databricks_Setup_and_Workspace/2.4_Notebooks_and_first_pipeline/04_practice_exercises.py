# Databricks notebook source
# MAGIC %md
# MAGIC # 2.4 | 04 Practice
# MAGIC 1. **Widget:** open `01_notebook_basics`, choose `hat`, and run the last cell again. What changed?
# MAGIC 2. **Volume:** upload `data/orders_2027-01-07.csv` into `shop_dev.sales.landing`.
# MAGIC 3. **Pipeline:** in `03_first_pipeline`, set `file_date` to `2027-01-07` and run everything. How many rows are in the file, and how many are clean?
# MAGIC 4. **Think:** look at `orders_clean` now. Where are the orders of 6 January?
# MAGIC 5. **SQL:** write a query on `orders_clean` that shows the amount for each customer.

# COMMAND ----------

# Exercise 5: try it here


# COMMAND ----------

# MAGIC %md
# MAGIC ### Answers
# MAGIC 3. The file has 5 rows and 3 are clean: one row is a duplicate, and one has no quantity.
# MAGIC 4. They are gone from the table, because `overwrite` replaces all the rows. The file is still in the volume, so you can load it again. Module 5 shows how to add new files without losing the old rows.
# MAGIC 5. Solution:
# MAGIC ```sql
# MAGIC SELECT customer_id, SUM(amount) AS total_amount
# MAGIC FROM shop_dev.sales.orders_clean
# MAGIC GROUP BY customer_id
# MAGIC ORDER BY total_amount DESC;
# MAGIC ```
