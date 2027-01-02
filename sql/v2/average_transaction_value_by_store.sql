-- Business question:
-- Which store has the highest average transaction value?

-- Purpose:
-- First calculate the total sales for each transaction.
-- Then calculate the average transaction value for each store.

-- Tables used:
-- v2.stores
-- v2.transactions
-- v2.transaction_items

SELECT
    store_name,
    AVG(transaction_total) AS average_transaction_value
FROM (
    SELECT
        s.store_name,
        ti.transaction_id,
        SUM(ti.line_sales) AS transaction_total
    FROM v2.stores s
    JOIN v2.transactions t
        ON s.store_id = t.store_id
    JOIN v2.transaction_items ti
        ON t.transaction_id = ti.transaction_id
    GROUP BY ti.transaction_id, s.store_name
) AS transaction_totals
GROUP BY store_name
ORDER BY average_transaction_value DESC;