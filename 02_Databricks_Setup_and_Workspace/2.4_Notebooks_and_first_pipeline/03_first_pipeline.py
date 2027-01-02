# Databricks notebook source
# MAGIC %md
# MAGIC # 2.4 | 03 My first pipeline
# MAGIC **Goal:** load a file, transform it, and save a table.
# MAGIC
# MAGIC | Step | From | To |
# MAGIC |---|---|---|
# MAGIC | 1 Load | `/Volumes/shop_dev/sales/landing/` | DataFrame `raw` |
# MAGIC | 2 Transform | `raw` | DataFrame `clean` |
# MAGIC | 3 Save | `clean` | table `shop_dev.sales.orders_clean` |
# MAGIC
# MAGIC The notebook is safe to run again.

# COMMAND ----------

dbutils.widgets.text("file_date", "2027-01-06")
file_date = dbutils.widgets.get("file_date")
path = f"/Volumes/shop_dev/sales/landing/orders_{file_date}.csv"
print(path)

# COMMAND ----------

# Step 1: load the file
raw = (spark.read
    .option("header", True)
    .schema("order_id INT, customer_id STRING, product STRING, quantity INT, unit_price DECIMAL(10,2), order_date DATE")
    .csv(path))
display(raw)

# COMMAND ----------

# Step 2: transform it
from pyspark.sql import functions as F

clean = (raw
    .dropDuplicates(["order_id"])
    .filter("quantity > 0")
    .withColumn("product", F.lower(F.trim("product")))
    .withColumn("amount", F.col("quantity") * F.col("unit_price")))
display(clean.orderBy("order_id"))
print("Rows in the file:", raw.count(), "| Clean rows:", clean.count())

# COMMAND ----------

# Step 3: save it as a table
clean.write.mode("overwrite").saveAsTable("shop_dev.sales.orders_clean")

# COMMAND ----------

# MAGIC %sql
# MAGIC -- A view is a saved query. It reads the table each time you use it
# MAGIC CREATE OR REPLACE VIEW shop_dev.sales.revenue_by_product AS
# MAGIC SELECT product, SUM(quantity) AS items_sold, SUM(amount) AS revenue
# MAGIC FROM shop_dev.sales.orders_clean
# MAGIC GROUP BY product

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM shop_dev.sales.revenue_by_product
# MAGIC ORDER BY revenue DESC
