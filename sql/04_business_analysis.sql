
/*
PROJECT: Olist E-Commerce Analytics
FILE: 04_business_analysis.sql

PURPOSE:
Investigate business performance using the Olist dataset.

BUSINESS AREAS:
1. Monthly sales and revenue trends
2. Product category performance
3. Seller performance
4. Delivery and operational efficiency
5. Customer purchasing behaviour
6. Delivery Performance and Customer Reviews

METRIC NOTE:
Sales value in this script is calculated using order item prices.
It does not represent profit or net payment value.
*/


-- =====================================================
-- 1. MONTHLY SALES AND REVENUE TRENDS
-- =====================================================

-- Business question:
-- How does completed sales value change over time?

SELECT
    DATE_TRUNC('month', o.order_purchase_timestamp)::DATE
        AS sales_month,
    COUNT(DISTINCT o.order_id) AS total_orders,
    SUM(oi.price) AS total_product_sales,
    SUM(oi.freight_value) AS total_freight_value
FROM orders o
JOIN order_items oi
    ON o.order_id = oi.order_id
WHERE o.order_status = 'delivered'
GROUP BY DATE_TRUNC('month', o.order_purchase_timestamp)
ORDER BY sales_month;


-- Average order value (AOV)
-- Calculate each order's value before taking the average.
-- This avoids counting multi-item orders multiple times.

WITH order_values AS (
    SELECT
        o.order_id,
        SUM(oi.price) AS order_value
    FROM orders o
    JOIN order_items oi
        ON o.order_id = oi.order_id
    WHERE o.order_status = 'delivered'
    GROUP BY o.order_id
)

SELECT
    COUNT(*) AS delivered_orders,
    SUM(order_value) AS total_product_sales,
    ROUND(AVG(order_value), 2) AS average_order_value
FROM order_values;


-- =====================================================
-- 2. PRODUCT CATEGORY PERFORMANCE
-- =====================================================

-- Business question:
-- Which product categories contribute the most sales?

SELECT
    COALESCE(
        pct.product_category_name_english,
        p.product_category_name,
        'Unknown'
    ) AS product_category,
    COUNT(*) AS total_order_items,
    COUNT(DISTINCT oi.order_id) AS total_orders,
    SUM(oi.price) AS total_product_sales,
    ROUND(AVG(oi.price), 2) AS average_item_price
FROM order_items oi
JOIN orders o
    ON oi.order_id = o.order_id
JOIN products p
    ON oi.product_id = p.product_id
LEFT JOIN product_category_name_translation pct
    ON p.product_category_name = pct.product_category_name
WHERE o.order_status = 'delivered'
GROUP BY
    COALESCE(
        pct.product_category_name_english,
        p.product_category_name,
        'Unknown'
    )
ORDER BY total_product_sales DESC
LIMIT 10;


-- =====================================================
-- 3. SELLER PERFORMANCE
-- =====================================================

-- Business question:
-- Which sellers generate the highest product sales value?

SELECT
    s.seller_id,
    s.seller_city,
    s.seller_state,
    COUNT(*) AS total_order_items,
    COUNT(DISTINCT oi.order_id) AS total_orders,
    SUM(oi.price) AS total_product_sales,
    ROUND(AVG(oi.price), 2) AS average_item_price
FROM sellers s
JOIN order_items oi
    ON s.seller_id = oi.seller_id
JOIN orders o
    ON oi.order_id = o.order_id
WHERE o.order_status = 'delivered'
GROUP BY
    s.seller_id,
    s.seller_city,
    s.seller_state
ORDER BY total_product_sales DESC
LIMIT 15;


-- =====================================================
-- 4. DELIVERY AND OPERATIONAL PERFORMANCE
-- =====================================================

-- Business question:
-- How long does delivery take on average?

SELECT
    COUNT(*) AS delivered_orders,
    ROUND(
        AVG(
            EXTRACT(
                EPOCH FROM (
                    o.order_delivered_customer_date
                    - o.order_purchase_timestamp
                )
            ) / 86400
        ),
        2
    ) AS average_delivery_days
FROM orders o
WHERE o.order_status = 'delivered'
  AND o.order_delivered_customer_date IS NOT NULL
  AND o.order_purchase_timestamp IS NOT NULL;


-- Actual delivery compared with estimated delivery

SELECT
    CASE
        WHEN order_delivered_customer_date
             <= order_estimated_delivery_date
            THEN 'On or Before Estimated Date'
        ELSE 'Delivered Late'
    END AS delivery_performance,
    COUNT(*) AS total_orders
FROM orders
WHERE order_status = 'delivered'
  AND order_delivered_customer_date IS NOT NULL
  AND order_estimated_delivery_date IS NOT NULL
GROUP BY delivery_performance
ORDER BY total_orders DESC;


-- Average delivery delay in days for late deliveries

SELECT
    COUNT(*) AS late_delivered_orders,
    ROUND(
        AVG(
            order_delivered_customer_date::DATE
            - order_estimated_delivery_date
        ),
        2
    ) AS average_days_late
FROM orders
WHERE order_status = 'delivered'
  AND order_delivered_customer_date IS NOT NULL
  AND order_estimated_delivery_date IS NOT NULL
  AND order_delivered_customer_date::DATE
      > order_estimated_delivery_date;


-- Complete delivery performance summary

SELECT
    COUNT(*) AS total_delivered_orders,

    COUNT(*) FILTER (
        WHERE order_delivered_customer_date
              <= order_estimated_delivery_date
    ) AS on_time_orders,

    COUNT(*) FILTER (
        WHERE order_delivered_customer_date
              > order_estimated_delivery_date
    ) AS late_orders,

    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE order_delivered_customer_date
                  <= order_estimated_delivery_date
        ) / COUNT(*),
        2
    ) AS on_time_percentage,

    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE order_delivered_customer_date
                  > order_estimated_delivery_date
        ) / COUNT(*),
        2
    ) AS late_percentage,

    ROUND(
        AVG(
            EXTRACT(EPOCH FROM (
                order_delivered_customer_date
                - order_purchase_timestamp
            )) / 86400
        )::numeric,
        2
    ) AS average_delivery_days

FROM orders
WHERE order_status = 'delivered'
  AND order_delivered_customer_date IS NOT NULL
  AND order_estimated_delivery_date IS NOT NULL;


-- =====================================================
-- 5. CUSTOMER PURCHASING BEHAVIOUR
-- =====================================================

-- Business question:
-- How many customers have made repeat purchases?

SELECT
    COUNT(*) AS total_customers,
    COUNT(*) FILTER (
        WHERE customer_order_count = 1
    ) AS one_time_customers,
    COUNT(*) FILTER (
        WHERE customer_order_count > 1
    ) AS repeat_customers
FROM (
    SELECT
        c.customer_unique_id,
        COUNT(DISTINCT o.order_id) AS customer_order_count
    FROM customers c
    JOIN orders o
        ON c.customer_id = o.customer_id
    WHERE o.order_status = 'delivered'
    GROUP BY c.customer_unique_id
) customer_activity;


-- Customer purchase frequency

SELECT
    customer_order_count,
    COUNT(*) AS number_of_customers
FROM (
    SELECT
        c.customer_unique_id,
        COUNT(DISTINCT o.order_id) AS customer_order_count
    FROM customers c
    JOIN orders o
        ON c.customer_id = o.customer_id
    WHERE o.order_status = 'delivered'
    GROUP BY c.customer_unique_id
) customer_activity
GROUP BY customer_order_count
ORDER BY customer_order_count;


-- Customer distribution: One-time vs Repeat customers

WITH customer_order_frequency AS (
    SELECT
        c.customer_unique_id,
        COUNT(DISTINCT o.order_id) AS frequency
    FROM orders o
    JOIN customers c
        ON o.customer_id = c.customer_id
    WHERE o.order_status = 'delivered'
    GROUP BY c.customer_unique_id
)

SELECT
    CASE
        WHEN frequency = 1 THEN 'One-time customers'
        ELSE 'Repeat customers'
    END AS customer_type,

    COUNT(*) AS total_customers,

    ROUND(
        100.0 * COUNT(*) / SUM(COUNT(*)) OVER (),
        2
    ) AS customer_percentage

FROM customer_order_frequency
GROUP BY
    CASE
        WHEN frequency = 1 THEN 'One-time customers'
        ELSE 'Repeat customers'
    END
ORDER BY total_customers DESC;


-- =====================================================
-- 6. CUSTOMER RECENCY, FREQUENCY AND MONETARY VALUE
-- =====================================================

-- RFM-style customer analysis:
-- Recency: Days since last delivered purchase
-- Frequency: Number of delivered orders
-- Monetary: Total product sales value

WITH order_values AS (
    SELECT
        o.order_id,
        o.customer_id,
        o.order_purchase_timestamp,
        SUM(oi.price) AS order_value
    FROM orders o
    JOIN order_items oi
        ON o.order_id = oi.order_id
    WHERE o.order_status = 'delivered'
    GROUP BY
        o.order_id,
        o.customer_id,
        o.order_purchase_timestamp
),

customer_rfm AS (
    SELECT
        c.customer_unique_id,
        MAX(ov.order_purchase_timestamp) AS last_purchase_date,
        COUNT(DISTINCT ov.order_id) AS frequency,
        SUM(ov.order_value) AS monetary
    FROM order_values ov
    JOIN customers c
        ON ov.customer_id = c.customer_id
    GROUP BY c.customer_unique_id
)

SELECT
    customer_unique_id,
    (SELECT MAX(order_purchase_timestamp)
 FROM orders
 WHERE order_status = 'delivered') - last_purchase_date
    AS recency_interval,
    frequency,
    ROUND(monetary, 2) AS monetary_value
FROM customer_rfm
ORDER BY monetary_value DESC
LIMIT 20;


-- =====================================================
-- 7. DELIVERY PERFORMANCE AND CUSTOMER SATISFACTION
-- =====================================================

-- Business question:
-- Do late deliveries receive lower customer review scores?

WITH reviews_by_order AS (
    SELECT
        order_id,
        AVG(review_score::numeric) AS average_review_score
    FROM order_reviews
    GROUP BY order_id
),

delivery_status AS (
    SELECT
        order_id,
        CASE
            WHEN order_delivered_customer_date
                 <= order_estimated_delivery_date
            THEN 'On-time'
            ELSE 'Late'
        END AS delivery_category
    FROM orders
    WHERE order_status = 'delivered'
      AND order_delivered_customer_date IS NOT NULL
      AND order_estimated_delivery_date IS NOT NULL
)

SELECT
    d.delivery_category,
    COUNT(*) AS total_orders,
    COUNT(r.order_id) AS orders_with_reviews,

    ROUND(
        AVG(r.average_review_score),
        2
    ) AS average_review_score,

    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE r.average_review_score <= 2
        ) / NULLIF(COUNT(r.order_id), 0),
        2
    ) AS low_review_percentage

FROM delivery_status d
LEFT JOIN reviews_by_order r
    ON d.order_id = r.order_id

GROUP BY d.delivery_category
ORDER BY d.delivery_category;
