# Databricks notebook source
# MAGIC %md
# MAGIC # 1.3 | 02 Practice
# MAGIC **Run first:** the next cell. It creates the `clicks` view again, because each notebook has its own temporary views.
# MAGIC
# MAGIC 1. In PySpark, count the clicks for each **page** on sale day.
# MAGIC 2. Write the same question in Spark SQL.
# MAGIC 3. Which line starts the work, and which line causes the shuffle?

# COMMAND ----------

SAMPLE = [
    ("sale", "shoes", "home", 5),
    ("sale", "shoes", "offers", 4),
    ("sale", "bag", "search", 3),
    ("sale", "hat", "home", 3),
    ("normal", "shoes", "home", 2),
    ("normal", "bag", "search", 1),
]
rows = [(day, product, page) for day, product, page, n in SAMPLE for _ in range(n)]
spark.createDataFrame(rows, "day string, product string, page string").createOrReplaceTempView("clicks")

# COMMAND ----------

# Exercise 1: your PySpark code here


# COMMAND ----------

# MAGIC %sql
# MAGIC -- Exercise 2: replace the next line with your SQL
# MAGIC SELECT * FROM clicks

# COMMAND ----------

# MAGIC %md
# MAGIC ### Solution
# MAGIC ```python
# MAGIC spark.table("clicks").filter("day = 'sale'").groupBy("page").count().show()
# MAGIC ```
# MAGIC ```sql
# MAGIC SELECT page, count(*) AS clicks FROM clicks WHERE day = 'sale' GROUP BY page
# MAGIC ```
# MAGIC Both give home 8, offers 4, search 3.
# MAGIC
# MAGIC **Exercise 3:** `show()` is the action that starts the work. `groupBy` causes the shuffle.
