# Exploratory Data Analysis – Olist E-Commerce Dataset

## 1. Objective

The purpose of this exploratory analysis was to understand the structure and characteristics of the Olist e-commerce dataset using SQL before proceeding to more detailed business analysis.

The analysis focused on exploring order statuses, filtering and sorting order-item records, calculating descriptive statistics, and identifying products with the highest order-item activity.

## 2. Analysis Performed

### 2.1 Table Previews

Retrieved sample records from all nine tables to understand their structure and inspect the available fields:

- Customers
- Sellers
- Products
- Orders
- Order Items
- Order Payments
- Order Reviews
- Geolocation
- Product Category Name Translation

This provided an initial overview of the dataset and its different entities.

### 2.2 Order Status Exploration

Explored the order lifecycle using the `orders` table.

The queries included:

- Counting the total number of orders.
- Calculating the distribution of orders across different statuses.
- Retrieving sample delivered orders.
- Retrieving sample cancelled orders.
- Retrieving sample shipped orders.
- Identifying orders classified as either `cancelled` or `unavailable`.
- Filtering delivered orders purchased during 2018.

These queries were intended to establish an understanding of order-status patterns and the different stages of order fulfilment.

### 2.3 Order Item Filtering and Sorting

Used filtering and sorting operations on the `order_items` table to examine product prices.

The analysis included:

- Identifying products priced above 100.
- Retrieving the ten most expensive order items.
- Filtering products priced between 50 and 100.
- Identifying the lowest-priced order items below 50.

These queries helped explore the distribution of item prices and practise SQL filtering using `WHERE`, `BETWEEN`, `ORDER BY`, and `LIMIT`.

### 2.4 Descriptive Statistics

Calculated descriptive statistics for order-item prices using aggregate functions.

The metrics included:

- Total number of order-item records.
- Total product value.
- Average item price.
- Minimum item price.
- Maximum item price.

A separate query calculated:

- Total product value.
- Total freight value.
- Combined product and freight value.

This provided an initial quantitative overview of product pricing and freight costs.

### 2.5 Product Performance

Explored product-level sales activity using the `products` and `order_items` tables.

The analysis included:

- Previewing product IDs and their associated categories.
- Identifying the top ten products by number of order-item records.
- Counting the number of distinct orders containing each product.
- Calculating total product revenue for each product.
- Calculating average item price for each product.

The results were intended to help identify products with higher order activity and compare their sales contribution.

## 3. SQL Concepts Applied

The exploratory analysis involved the following SQL concepts:

- `SELECT` and `LIMIT` for retrieving sample records.
- `WHERE` and `IN` for filtering records.
- `BETWEEN` for price-range filtering.
- `ORDER BY` for sorting results.
- `COUNT()` and `COUNT(DISTINCT)` for record and order counts.
- `SUM()`, `AVG()`, `MIN()`, and `MAX()` for descriptive statistics.
- `GROUP BY` for aggregating records by order status and product.
- Timestamp filtering for analysing orders purchased during a specific year.

## 4. Scope and Limitations

- The analysis was exploratory and focused on understanding the dataset rather than establishing final business conclusions.
- Sample previews and limited result sets were used for initial inspection.
- Product performance was ranked using order-item row counts, not unique customer counts.
- The product revenue calculation used item prices and did not include freight charges.
- The SQL script contains the analytical queries; numerical findings should be added only after verifying the corresponding query outputs.

## 5. Outcome

This stage established an initial understanding of the dataset's structure, order-status fields, item-price distribution, aggregate measures, and product-level activity.

The exploratory work provided a foundation for the subsequent business analysis, which examined sales trends, category and seller performance, customer purchasing behaviour, repeat purchases, RFM metrics, and delivery performance.
