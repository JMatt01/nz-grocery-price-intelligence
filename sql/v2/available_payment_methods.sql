-- Business question:
-- What payment methods are available to customers?

-- Purpose:
-- Identify the unique payment methods recorded
-- across all transactions.

-- Tables used:
-- v2.transactions

SELECT DISTINCT
    t.payment_method
FROM v2.transactions t;