-- Business question:
-- How does total sales revenue change month by month across all stores?

-- Purpose:
-- Calculate monthly revenue to identify seasonal patterns,
-- stronger sales periods, and weaker sales periods.
-- The results can be used to create a monthly revenue trend chart
-- in Power BI or another visualisation tool.

-- Tables used:
-- v2.transactions: Provides transaction dates.
-- v2.transaction_items: Provides sales revenue for each transaction line.

SELECT
    DATE_TRUNC('month', t.transaction_date) AS sales_month,
    SUM(ti.line_sales) AS monthly_revenue
FROM v2.transactions t
JOIN v2.transaction_items ti
    ON t.transaction_id = ti.transaction_id
GROUP BY sales_month
ORDER BY sales_month;