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

## Python-Based Exploratory Data Analysis

Python and Pandas were used to extend the SQL exploratory analysis, examine monthly sales trends, and evaluate product category performance.

### 1. Monthly Sales and Order Volume

**Objective:** Identify monthly trends in product sales and delivered order volume.

**Methodology:**
- Filtered the orders dataset to include delivered orders.
- Extracted the purchase month from `order_purchase_timestamp`.
- Joined delivered orders with order items using `order_id`.
- Aggregated product sales using the `price` column.
- Counted distinct orders per month to avoid counting individual items as separate orders.

**Key Findings:**
- November 2017 recorded the highest monthly product sales at **987,765.37**.
- November 2017 also recorded the highest delivered order volume at **7,289 orders**.
- May 2018 recorded the second-highest monthly product sales at **977,544.69**.
- Monthly sales and order volume generally increased through 2017, with month-to-month fluctuations.
- The dataset contains sparse observations in the early months of 2016 and ends in August 2018.

**Visualisation:** `monthly_sales_trend.png`

### 2. Product Category Performance

**Objective:** Identify the product categories generating the highest sales and the categories with the greatest item volume.

**Methodology:**
- Joined `order_items` with `products` using `product_id`.
- Joined the resulting dataset with `product_category_name_translation` to obtain English category names.
- Grouped records by product category.
- Calculated total product sales, items sold, and distinct orders per category.
- Ranked categories separately by sales and item volume.

**Top Categories by Product Sales:**

| Category | Product Sales |
|---|---:|
| Health & Beauty | 1,258,681.34 |
| Watches & Gifts | 1,205,005.68 |
| Bed/Bath/Table | 1,036,988.68 |
| Sports & Leisure | 988,048.97 |
| Computers & Accessories | 911,954.32 |

**Top Categories by Items Sold:**

| Category | Items Sold |
|---|---:|
| Bed/Bath/Table | 11,115 |
| Health & Beauty | 9,670 |
| Sports & Leisure | 8,641 |
| Furniture & Decor | 8,334 |
| Computers & Accessories | 7,827 |

**Key Findings:**
- Health & Beauty generated the highest product sales, despite ranking second in item volume.
- Bed/Bath/Table recorded the highest item volume but ranked third in product sales.
- Watches & Gifts ranked second in sales but seventh in item volume.
- The rankings demonstrate that high item volume and high revenue are not necessarily the same measure of category performance.

**Visualisation:** `category_performance.png`

### 3. Analytical Scope and Limitations

- Monthly sales analysis includes delivered orders only.
- Product category analysis includes all records in `order_items`; no order-status filter was applied.
- Product sales are calculated using item prices and exclude freight charges.
- The category results should therefore not be directly compared with delivered-order-only category results from SQL.
- Sparse early-month observations limit meaningful month-to-month comparisons for 2016.
- The dataset ends in August 2018; findings describe the available observation period and should not be interpreted as current business performance.

### 4. Python Tools and Concepts Applied

- **Pandas:** Data loading, filtering, merging, grouping, aggregation, sorting and date extraction.
- **SQLAlchemy:** Connecting Python to the PostgreSQL database.
- **Matplotlib:** Creating monthly trend and category performance visualisations.
- **Data aggregation:** Calculating sales, item volume and distinct order counts.
- **Data interpretation:** Comparing revenue performance with sales volume to identify differences across product categories.