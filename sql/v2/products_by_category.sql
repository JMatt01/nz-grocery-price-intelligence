-- Business question:
-- Which products belong to each category?

-- Purpose:
-- Retrieve product names, categories, and regular prices
-- to explore the product catalogue.

-- Tables used:
-- v2.products

SELECT
    p.name,
    p.category,
    p.regular_price
FROM v2.products p
ORDER BY p.category, p.name;