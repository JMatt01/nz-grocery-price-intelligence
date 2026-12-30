-- Units sold by store, excluding negative quantities
SELECT s.name, SUM(r.quantity) AS units_sold
FROM raw_sales r
JOIN stores s ON r.store_id = s.store_id
WHERE r.quantity > 0
GROUP BY s.name
ORDER BY units_sold DESC;