
/*
PROJECT: Olist E-Commerce Analytics
FILE: 02_data_validation.sql

PURPOSE:
Validate the imported Olist tables by checking:
1. Table row counts
2. Missing identifiers
3. Duplicate records
4. Referential integrity
5. Database schema and column metadata
*/

-- =====================================================
-- 1. ROW COUNTS FOR ALL NINE TABLES
-- =====================================================

SELECT 'customers' AS table_name, COUNT(*) AS row_count FROM customers
UNION ALL
SELECT 'sellers', COUNT(*) FROM sellers
UNION ALL
SELECT 'products', COUNT(*) FROM products
UNION ALL
SELECT 'geolocation', COUNT(*) FROM geolocation
UNION ALL
SELECT 'product_category_name_translation', COUNT(*) FROM product_category_name_translation
UNION ALL
SELECT 'orders', COUNT(*) FROM orders
UNION ALL
SELECT 'order_items', COUNT(*) FROM order_items
UNION ALL
SELECT 'order_payments', COUNT(*) FROM order_payments
UNION ALL
SELECT 'order_reviews', COUNT(*) FROM order_reviews
ORDER BY table_name;


-- =====================================================
-- 2. MISSING IDENTIFIER CHECKS
-- =====================================================

SELECT
    COUNT(*) FILTER (WHERE order_id IS NULL) AS missing_order_ids
FROM orders;

SELECT
    COUNT(*) FILTER (WHERE customer_id IS NULL) AS missing_customer_ids
FROM customers;

SELECT
    COUNT(*) FILTER (WHERE product_id IS NULL) AS missing_product_ids
FROM products;


-- =====================================================
-- 3. CUSTOMER ID UNIQUENESS
-- =====================================================

SELECT
    COUNT(*) AS total_customer_rows,
    COUNT(DISTINCT customer_id) AS unique_customer_ids
FROM customers;


-- =====================================================
-- 4. ORDER ITEM UNIQUENESS
-- =====================================================

SELECT
    COUNT(*) AS total_order_item_rows,
    COUNT(DISTINCT (order_id, order_item_id))
        AS unique_order_item_pairs
FROM order_items;


-- =====================================================
-- 5. REFERENTIAL INTEGRITY CHECKS
-- =====================================================

-- Order items without matching products

SELECT COUNT(*) AS items_without_products
FROM order_items oi
LEFT JOIN products p
    ON oi.product_id = p.product_id
WHERE p.product_id IS NULL;


-- Order items without matching orders

SELECT COUNT(*) AS items_without_orders
FROM order_items oi
LEFT JOIN orders o
    ON oi.order_id = o.order_id
WHERE o.order_id IS NULL;


-- Order items without matching sellers

SELECT COUNT(*) AS items_without_sellers
FROM order_items oi
LEFT JOIN sellers s
    ON oi.seller_id = s.seller_id
WHERE s.seller_id IS NULL;


-- =====================================================
-- 6. DATABASE SCHEMA INSPECTION
-- =====================================================

SELECT
    table_name,
    column_name,
    data_type,
    is_nullable
FROM information_schema.columns
WHERE table_schema = 'public'
ORDER BY table_name, ordinal_position;


-- =====================================================
-- 7. PRODUCTS TABLE COLUMN INSPECTION
-- =====================================================

SELECT
    column_name,
    data_type
FROM information_schema.columns
WHERE table_schema = 'public'
  AND table_name = 'products'
ORDER BY ordinal_position;
