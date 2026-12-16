# E-Commerce Multi-Vendor Operations & Customer Intelligence

An end-to-end e-commerce analytics project using PostgreSQL, SQL and Python to investigate marketplace performance, customer purchasing behaviour, seller performance and delivery operations.

**Project Status:** In Progress

---

## Project Overview

Olist is a Brazilian e-commerce platform that connects multiple sellers with customers. This project uses the Brazilian E-Commerce Public Dataset by Olist to explore historical marketplace transactions and uncover insights into business performance and customer behaviour.

The project follows an end-to-end analytics workflow, transforming raw transactional data into structured information, analysing business performance through SQL, and developing further insights using Python and data visualisation.

The ultimate goal is to demonstrate how data analytics can support operational improvements, customer retention strategies and informed business decision-making.

## Business Objectives

The project focuses on five key business areas:

**1. Revenue and Sales Performance**
- Analyse monthly sales trends and order distribution.
- Identify high-performing product categories.
- Examine average order value and revenue patterns.

**2. Customer Behaviour**
- Understand customer purchasing frequency and order value.
- Analyse recency, frequency and monetary behaviour.
- Identify patterns in repeat purchasing.

**3. Seller Performance**
- Evaluate seller activity and sales contribution.
- Compare seller performance across marketplace transactions.

**4. Delivery and Operations**
- Analyse delivery timelines and estimated delivery performance.
- Identify late deliveries and operational patterns.
- Investigate the relationship between delivery performance and customer reviews.

**5. Customer Retention**
- Explore repeat purchasing behaviour.
- Identify customer groups that may require retention attention.
- Develop customer retention insights using transactional behaviour.

*Note: The Olist dataset does not contain a direct customer churn label. Any future churn-related analysis will therefore require a clearly defined behavioural proxy rather than treating customers as having a confirmed churn status.*

## Dataset

**Brazilian E-Commerce Public Dataset by Olist**

Source: [Kaggle – Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

The dataset contains nine interconnected tables covering:

- Customers
- Sellers
- Orders
- Order items
- Products
- Payments
- Reviews
- Geolocation
- Product category name translations

The data was organised into a relational PostgreSQL database to enable structured querying and analysis.

Raw dataset files are not included in this repository. Please download them from the original Kaggle source and refer to `data/README.md` for data organisation and setup guidance.

## Tools and Technologies

| Area | Tools |
|---|---|
| Database | PostgreSQL |
| Database Management | pgAdmin |
| Querying and Analysis | SQL |
| Programming | Python |
| Data Manipulation | Pandas, NumPy |
| Data Visualisation | Matplotlib, Seaborn |
| Dashboarding | Tableau |
| Version Control | Git, GitHub |

## Project Workflow

The project follows these stages:

1. Dataset inspection and initial profiling.
2. Relational database design and PostgreSQL data loading.
3. Data validation and quality checks.
4. Exploratory data analysis using SQL.
5. Business analysis and insight generation using SQL.
6. Python-based analysis and customer behaviour exploration.
7. Customer segmentation and retention analysis.
8. Data visualisation and dashboard development.
9. Business recommendations and final documentation.

## Current Progress

### Completed

- Repository and project folder structure.
- Initial profiling of all nine source tables.
- Relational database design and PostgreSQL setup.
- SQL schema creation.
- Data validation and quality checks.
- Exploratory SQL analysis.
- Business analysis covering sales, products, sellers, customers and delivery operations.
- Documentation of SQL queries and findings.

### In Progress / Planned

- Python-based exploratory analysis and data manipulation.
- Further customer segmentation and retention analysis.
- Data visualisation.
- Interactive Tableau dashboard.
- Final business recommendations and project documentation.

## Selected Business Findings

Initial SQL business analysis produced the following findings:

- **Sales performance:** November 2017 recorded the highest monthly order volume in the analysed period, with 7,289 delivered orders.
- **Product categories:** Health & Beauty generated the highest product sales among the top ten categories analysed, at 1,233,131.72.
- **Seller performance:** The highest-selling seller in the analysed seller ranking generated 226,987.93 in product sales.
- **Customer behaviour:** Approximately 97% of identified customers made only one delivered purchase, while 3% made repeat purchases.
- **Delivery performance:** 91.89% of eligible delivered orders arrived on or before the estimated delivery date.
- **Customer satisfaction:** Late deliveries had an average review score of 2.57, compared with 4.29 for on-time deliveries.

These findings describe the analysed historical dataset and are intended to guide further investigation. The relationship between delivery performance and review scores indicates an association, not proof of causation.

*Monetary figures are presented in the dataset's reported units. Product sales figures exclude freight unless otherwise specified.*

## Repository Structure

```text
olist-ecommerce-analytics/
│
├── data/
│   └── README.md
│
├── python/
│   └── README.md
│
├── reports/
│   ├── business_analysis.md
│   ├── data_validation.md
│   └── exploratory_analysis.md
│
├── sql/
│   ├── 01_schema_creation.sql
│   ├── 02_data_validation.sql
│   ├── 03_exploratory_analysis.sql
│   ├── 04_business_analysis.sql
│   └── README.md
│
├── .gitignore
└── README.md
```

## Expected Deliverables

- Documented SQL scripts for database creation, validation and business analysis.
- Python scripts for data exploration and analysis.
- Customer purchasing behaviour and retention insights.
- Data visualisations and an interactive dashboard.
- A final report containing key findings and business recommendations.

## Project Objective

The objective of this project is to demonstrate the practical application of relational databases, SQL querying, Python-based analysis and data visualisation to solve business-oriented analytical problems.

By connecting operational data with customer behaviour and marketplace performance, the project aims to translate transactional information into meaningful, actionable business insights.
