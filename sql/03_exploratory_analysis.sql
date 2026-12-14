
/*
PROJECT: Olist E-Commerce Analytics
FILE: 03_exploratory_analysis.sql

PURPOSE:
Perform initial exploratory data analysis using SQL.

AREAS:
1. Table previews
2. Order status exploration
3. Filtering and sorting
4. Descriptive statistics
5. Product performance
*/


-- =====================================================
-- 1. TABLE PREVIEWS
-- =====================================================

SELECT * FROM customers LIMIT 10;

SELECT * FROM sellers LIMIT 10;

SELECT * FROM products LIMIT 10;

SELECT * FROM orders LIMIT 10;

SELECT * FROM order_items LIMIT 10;

SELECT * FROM order_payments LIMIT 10;

SELECT * FROM order_reviews LIMIT 10;

SELECT * FROM geolocation LIMIT 10;

SELECT * FROM product_category_name_translation LIMIT 10;


-- =====================================================
-- 2. ORDER STATUS EXPLORATION
-- =====================================================

-- Overall order count

SELECT COUNT(*) AS total_orders
FROM orders;


-- Distribution of orders by status

SELECT
    order_status,
    COUNT(*) AS number_of_orders
FROM orders
GROUP BY order_status
ORDER BY number_of_orders DESC;


-- Delivered orders

SELECT
    order_id,
    order_status,
    order_purchase_timestamp
FROM orders
WHERE order_status = 'delivered'
LIMIT 15;


-- Cancelled orders

SELECT
    order_id,
    order_status,
    order_purchase_timestamp
FROM orders
WHERE order_status = 'cancelled'
LIMIT 15;


-- Shipped orders

SELECT
    order_id,
    order_status
FROM orders
WHERE order_status = 'shipped'
LIMIT 10;


-- Cancelled or unavailable orders

SELECT
    order_id,
    order_status,
    order_purchase_timestamp
FROM orders
WHERE order_status IN ('cancelled', 'unavailable');


-- Delivered orders purchased during 2018

SELECT
    order_id,
    order_status,
    order_purchase_timestamp
FROM orders
WHERE order_status = 'delivered'
  AND order_purchase_timestamp >= TIMESTAMP '2018-01-01 00:00:00'
  AND order_purchase_timestamp < TIMESTAMP '2019-01-01 00:00:00'
LIMIT 15;


-- =====================================================
-- 3. ORDER ITEM FILTERING AND SORTING
-- =====================================================

-- Products priced above 100

SELECT
    order_id,
    order_item_id,
    product_id,
    price
FROM order_items
WHERE price > 100
LIMIT 10;


-- Most expensive order items

SELECT
    order_id,
    product_id,
    price
FROM order_items
ORDER BY price DESC
LIMIT 10;


-- Items priced between 50 and 100

SELECT
    order_id,
    product_id,
    price
FROM order_items
WHERE price BETWEEN 50 AND 100
ORDER BY price ASC
LIMIT 10;


-- Lowest-priced order items

SELECT
    order_id,
    product_id,
    price
FROM order_items
WHERE price < 50
ORDER BY price ASC
LIMIT 20;


-- =====================================================
-- 4. ORDER ITEM DESCRIPTIVE STATISTICS
-- =====================================================

SELECT
    COUNT(*) AS total_order_item_rows,
    SUM(price) AS total_product_value,
    AVG(price) AS average_item_price,
    MIN(price) AS cheapest_item,
    MAX(price) AS most_expensive_item
FROM order_items;


-- Product value and freight value

SELECT
    SUM(price) AS total_product_value,
    SUM(freight_value) AS total_freight_value,
    SUM(price + freight_value) AS total_order_item_value
FROM order_items;


-- =====================================================
-- 5. PRODUCT PERFORMANCE
-- =====================================================

-- Preview product information

SELECT
    product_id,
    product_category_name
FROM products
LIMIT 10;


-- Top 10 products by number of order-item rows

SELECT
    product_id,
    COUNT(*) AS total_order_item_rows,
    COUNT(DISTINCT order_id) AS orders_containing_product,
    SUM(price) AS total_product_revenue,
    AVG(price) AS average_item_price
FROM order_items
GROUP BY product_id
ORDER BY total_order_item_rows DESC
LIMIT 10;
