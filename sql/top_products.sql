-- Top five products by units sold, excluding negative quantities
SELECT p.name, SUM(r.quantity) AS units_sold
FROM raw_sales r
JOIN products p ON r.product_id = p.product_id
WHERE r.quantity > 0
GROUP BY p.name
ORDER BY units_sold DESC
LIMIT 5;