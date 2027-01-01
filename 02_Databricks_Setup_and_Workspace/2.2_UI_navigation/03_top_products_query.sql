-- 2.2 | 03 Top products
-- Copy this query into the SQL Editor and run it on a SQL warehouse.
SELECT product,
       SUM(quantity)              AS items_sold,
       SUM(quantity * unit_price) AS revenue
FROM shop_dev.sales.orders
GROUP BY product
ORDER BY revenue DESC;
