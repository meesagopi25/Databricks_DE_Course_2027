# Databricks notebook source
# MAGIC %md
# MAGIC # 1.3 | 01 One question in PySpark and Spark SQL
# MAGIC **Goal:** count the clicks for each product on sale day, first in PySpark, then in Spark SQL.
# MAGIC **Run on:** serverless compute. New to Databricks? Do lesson 2.1 first, then come back.
# MAGIC
# MAGIC All rows are made-up sample data. The notebook saves nothing, so there is nothing to clean up.
# MAGIC The video reads a table called `sales.clicks`. Here we use a temporary view called `clicks`.

# COMMAND ----------

# Each row: day, product, page, number of clicks
SAMPLE = [
    ("sale", "shoes", "home", 5),
    ("sale", "shoes", "offers", 4),
    ("sale", "bag", "search", 3),
    ("sale", "hat", "home", 3),
    ("normal", "shoes", "home", 2),
    ("normal", "bag", "search", 1),
]

# One row per click
rows = [(day, product, page) for day, product, page, n in SAMPLE for _ in range(n)]
clicks = spark.createDataFrame(rows, "day string, product string, page string")
clicks.createOrReplaceTempView("clicks")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Transformations wait
# MAGIC This cell finishes quickly, because `filter` and `groupBy` only describe the work.

# COMMAND ----------

sale_clicks = (
    spark.table("clicks")
    .filter("day = 'sale'")  # narrow: no shuffle
    .groupBy("product")      # wide: needs a shuffle
    .count()
)

# COMMAND ----------

# MAGIC %md
# MAGIC ## An action starts the work
# MAGIC Expected: shoes 9, bag 3, hat 3. The order of the rows can differ.

# COMMAND ----------

sale_clicks.show()

# COMMAND ----------

# MAGIC %md
# MAGIC ## The same question in Spark SQL

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT product,
# MAGIC        count(*) AS clicks
# MAGIC FROM clicks
# MAGIC WHERE day = 'sale'
# MAGIC GROUP BY product

# COMMAND ----------

# MAGIC %md
# MAGIC ## Look at the plan
# MAGIC Find the word `Exchange` or `Shuffle`. That is where rows move between partitions.

# COMMAND ----------

sale_clicks.explain()
