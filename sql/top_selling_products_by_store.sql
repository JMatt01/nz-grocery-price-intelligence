-- Purpose: Find the best-selling products at Albany Store.
-- Metric: Total units sold.
-- Sorting: Highest to lowest.
-- Filters: Only include transactions from Albany Store.
-- However, if you want to find the best-selling products across other stores,
-- you can change the WHERE clause that filters for Albany Store.

SELECT
    s.store_name,
    p.name,
    SUM(ti.quantity) AS total_units_sold
FROM v2.stores s
JOIN v2.transactions t
    ON s.store_id = t.store_id
JOIN v2.transaction_items ti
    ON t.transaction_id = ti.transaction_id
JOIN v2.products p
    ON ti.product_id = p.product_id
WHERE s.store_name = 'Albany Store'
GROUP BY s.store_name, p.name
ORDER BY total_units_sold DESC;