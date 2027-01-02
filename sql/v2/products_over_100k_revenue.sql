-- Business question:
-- Which products have generated more than $100,000 in total sales revenue?

-- Purpose:
-- Identify high-revenue products across all stores and determine
-- which products contribute the most to overall sales.

-- Tables used:
-- v2.products: Provides product names and product IDs.
-- v2.transaction_items: Provides sales revenue for each product line.

SELECT
    p.name AS product_name,
    SUM(ti.line_sales) AS total_revenue
FROM v2.transaction_items ti
JOIN v2.products p
    ON ti.product_id = p.product_id
GROUP BY p.product_id, p.name
HAVING SUM(ti.line_sales) > 100000
ORDER BY SUM(ti.line_sales) DESC;