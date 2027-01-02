# Databricks notebook source
# MAGIC %md
# MAGIC # 2.4 | 01 Notebook basics
# MAGIC **Goal:** use two languages in one notebook, hand a result from SQL to Python, and add a widget.
# MAGIC
# MAGIC **Run first:** `02_create_shop_objects` from lesson 2.1. **Run on:** serverless compute.

# COMMAND ----------

# The default language of this notebook is Python, so this cell needs no magic command
shop = "Maya's shop"
print(f"Hello from {shop}")

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT product, quantity, unit_price
# MAGIC FROM shop_dev.sales.orders

# COMMAND ----------

# The result of the last SQL cell is waiting in Python, in a DataFrame called _sqldf
print("Rows from the SQL cell:", _sqldf.count())

# COMMAND ----------

# A widget is an input box at the top of the notebook
dbutils.widgets.dropdown("product", "shoes", ["shoes", "bag", "hat"])

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT order_id, order_date, quantity
# MAGIC FROM shop_dev.sales.orders
# MAGIC WHERE product = :product
