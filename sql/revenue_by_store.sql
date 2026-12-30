-- Revenue by store, excluding negative quantities
SELECT s.name, SUM(r.quantity * r.unit_price_paid) AS money
FROM raw_sales r
JOIN stores s ON r.store_id = s.store_id
WHERE r.quantity > 0
GROUP BY s.name
ORDER BY money DESC;