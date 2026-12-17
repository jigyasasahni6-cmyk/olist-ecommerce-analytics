# Data Validation Report – Olist E-Commerce Analytics

## 1. Objective

The purpose of data validation was to assess the completeness, consistency, and structural integrity of the nine source datasets before conducting business analysis.

The validation process was performed using PostgreSQL after importing the Olist CSV files into relational database tables.

## 2. Dataset Overview

The database contains nine tables:

| Table | Row Count |
|---|---:|
| customers | 99,441 |
| geolocation | 1,000,163 |
| order_items | 112,650 |
| sellers | 3,095 |
| products | 32,951 |
| product_category_name_translation | 71 |
| orders | 99,441 |
| order_payments | 103,886 |
| order_reviews | 99,224 |

These tables represent customer information, seller information, product details, order transactions, payment records, reviews, geographical information, and product category translations.

## 3. Validation Checks Performed

### 3.1 Table Row Counts

Verified the number of records imported into each of the nine tables to establish a baseline for subsequent analysis.

### 3.2 Missing Identifier Checks

Checked the primary identifier fields in the orders, customers, and products tables.

**Result:** No missing identifiers were found in these checks.

### 3.3 Customer Identifier Uniqueness

Checked whether `customer_id` values were unique in the customers table.

**Result:** Customer identifiers were unique.

### 3.4 Composite Key Validation

Checked the combination of `order_id` and `order_item_id` in the order_items table.

**Result:** The composite key combinations were unique across all 112,650 records.

### 3.5 Referential Integrity

Performed LEFT JOIN checks to identify records referencing missing parent records.

The following relationships were checked:

- Orders to customers
- Order items to orders
- Order items to products
- Order items to sellers

**Result:** No unmatched records were identified in these relationship checks.

### 3.6 Schema and Column Validation

Inspected table columns, PostgreSQL data types, and column properties using the information schema.

The products table was also inspected to verify its column definitions.

## 4. Validation Summary

| Validation Area | Result |
|---|---|
| Nine source tables imported | Verified |
| Missing order identifiers | 0 |
| Missing customer identifiers | 0 |
| Missing product identifiers | 0 |
| Duplicate customer identifiers | None found |
| Duplicate order-item composite keys | None found |
| Unmatched order-customer relationships | 0 |
| Unmatched item-order relationships | 0 |
| Unmatched item-product relationships | 0 |
| Unmatched item-seller relationships | 0 |
| Schema inspection | Completed |

## 5. Observations and Limitations

- The geolocation table contains 1,000,163 records and should not be assumed to have one unique record per ZIP-code prefix.
- The order_items table uses a composite identifier consisting of `order_id` and `order_item_id`.
- The order_reviews table was inspected as part of the database, but no claim of a unique review identifier constraint is made in this report.
- The validation checks documented here cover the tested identifiers and relationships. They do not imply that every column is free from missing values or other data-quality issues.

## 6. Conclusion

The validation process established that the nine Olist datasets were successfully imported into PostgreSQL and that the tested identifiers and key table relationships passed the recorded integrity checks.

This provided a structured foundation for exploratory analysis and subsequent business performance investigations.

**Related file:** `sql/02_data_validation.sql`

### Geolocation Data Quality

The geolocation table contains **1,000,163 records** across five columns: ZIP code prefix, latitude, longitude, city, and state.

**Findings:**
- No missing values were identified in any of the five columns.
- 128,174 duplicate combinations were identified when checking all five columns together.
- All columns have appropriate data types: integer for ZIP code prefixes, double precision for coordinates, and character varying for city and state.

**Handling decisions:**
- No missing-value treatment was required.
- Repeated combinations were retained in the source table rather than removed automatically.
- The duplicate count should be interpreted as repeated location records, not necessarily invalid ZIP code mappings.
- The original geolocation table was assessed directly in PostgreSQL to avoid loading more than one million records unnecessarily into Pandas.

**Conclusion:** The geolocation table has complete values across its assessed fields, with repeated location combinations noted for documentation and further investigation if needed.