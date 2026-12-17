# E-Commerce Multi-Vendor Operations & Customer Intelligence

An end-to-end e-commerce analytics project using PostgreSQL, SQL and Python to investigate marketplace performance, customer purchasing behaviour, seller performance and delivery operations.

**Project Status:** Core Analysis Completed | Dashboard Development Pending

---

## Project Overview

Olist is a Brazilian e-commerce platform connecting multiple sellers with customers. This project uses the Brazilian E-Commerce Public Dataset by Olist to analyse historical marketplace transactions and uncover insights into business performance, customer behaviour and operational efficiency.

The project follows an end-to-end analytics workflow, transforming raw transactional data into a relational PostgreSQL database, validating data quality, conducting SQL-based business analysis and performing further analysis using Python.

The objective is to demonstrate how structured data analysis can support operational improvements, customer engagement and informed business decision-making.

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
- Segment customers using RFM analysis.
- Identify customer groups that may require retention attention.
- Develop targeted business recommendations based on purchasing behaviour.

*Note: The dataset does not contain a direct customer churn label. RFM segmentation is descriptive and does not represent a predictive churn model.*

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

The source CSV files were imported into a relational PostgreSQL database to enable structured querying and analysis.

Raw dataset files and database credentials are not included in this repository.

Refer to `data/README.md` for data organisation guidance.

## Tools and Technologies

| Area | Tools |
|---|---|
| Database | PostgreSQL |
| Database Management | pgAdmin |
| Querying and Analysis | SQL |
| Programming | Python |
| Data Manipulation | Pandas, NumPy |
| Data Visualisation | Matplotlib, Seaborn |
| Database Connectivity | SQLAlchemy, psycopg2 |
| Environment Management | python-dotenv, virtual environment |
| Version Control | Git, GitHub |
| Development Environment | Visual Studio Code |

## Project Workflow

1. Dataset inspection and initial profiling.
2. Relational database design and PostgreSQL data loading.
3. Data validation and quality checks.
4. Exploratory data analysis using SQL.
5. Business analysis covering sales, products, sellers, customers and delivery operations.
6. Python-based exploratory analysis and customer behaviour analysis.
7. RFM scoring and customer segmentation.
8. Data visualisation and documentation of findings.
9. Business recommendations and project consolidation.

## Analysis and Implementation

### 1. PostgreSQL and SQL Analysis

SQL scripts were developed to create the relational schema, validate imported data and investigate business performance.

Key areas covered:
- Database schema creation and table relationships.
- Record counts, missing values and duplicate checks.
- Exploratory queries and business-level aggregations.
- Monthly sales and order analysis.
- Product category and seller performance.
- Customer repeat-purchase behaviour.
- Delivery performance and review-score comparisons.

**SQL scripts:**
- `01_schema_creation.sql`
- `02_data_validation.sql`
- `03_exploratory_analysis.sql`
- `04_business_analysis.sql`

### 2. Python Data Analysis

Python scripts were developed to connect to PostgreSQL, retrieve relevant datasets, perform data profiling and conduct customer and business analysis.

| Script | Purpose |
|---|---|
| `01_data_loading.py` | Database connection and table loading verification |
| `02_data_quality.py` | Data quality profiling and validation |
| `03_customer_analysis.py` | Customer purchase frequency and behavioural analysis |
| `04_exploratory_analysis.py` | Monthly sales and product category analysis |
| `05_visualisations.py` | Visualisation script |
| `06_rfm_analysis.py` | Customer-level RFM metrics, scoring and segmentation |

The Python workflow uses Pandas and NumPy for data manipulation and Matplotlib for visualisation.

### 3. RFM Customer Segmentation

Customer-level RFM analysis was conducted using delivered orders.

The three metrics are:

- **Recency:** Days since the customer's latest delivered purchase, measured relative to the dataset-derived reference date.
- **Frequency:** Number of distinct delivered orders.
- **Monetary:** Total product item value purchased, excluding freight.

Customers were assigned relative recency and monetary scores, while frequency scores used business-based purchase tiers.

Seven customer segments were developed:

- Champions
- Loyal Customers
- At-Risk Repeat Customers
- Promising High-Value Customers
- Recent One-Time Customers
- Hibernating Low-Value Customers
- Standard One-Time Customers

The analysis produced a customer-level dataset containing RFM metrics, individual scores, combined RFM scores and customer segment assignments.

**Output files:**
- `reports/rfm_customer_segments.csv`
- `reports/rfm_segment_distribution.png`
- `reports/rfm_analysis.md`

## Selected Business Findings

The analysis produced the following findings:

**Sales Performance**
- November 2017 recorded the highest monthly delivered order volume, with 7,289 orders.
- November 2017 also recorded the highest monthly product sales in the analysed period, at 987,765.37.
- May 2018 recorded product sales of 977,544.69.

**Product Categories**
- Health & Beauty was the highest-performing category by product sales in the SQL business analysis, generating 1,233,131.72.
- Bed, Bath & Table recorded the highest item volume in the SQL category analysis.

**Seller Performance**
- The highest-selling seller in the analysed seller ranking generated 226,987.93 in product sales.

**Customer Behaviour**
- 93,358 unique customers had at least one delivered order.
- 90,557 customers (approximately 97%) made only one delivered purchase.
- 2,801 customers (approximately 3%) made multiple delivered purchases.

**Delivery Performance**
- 91.89% of eligible delivered orders arrived on or before the estimated delivery date.
- 8.11% of eligible delivered orders arrived late.
- Average delivery duration was 12.56 days.

**Customer Satisfaction**
- Late deliveries had an average review score of 2.57.
- On-time deliveries had an average review score of 4.29.

**RFM Customer Segmentation**
- Promising High-Value Customers: 14,478 (15.51%).
- At-Risk Repeat Customers: 996 (1.07%).
- Loyal Customers: 1,773 (1.90%).
- Champions: 32 (0.03%).

These findings describe the historical dataset and are intended to guide further investigation. The relationship between delivery performance and review scores indicates an association, not proof of causation.

*Monetary figures are presented in the dataset's reported units. Product sales figures exclude freight unless otherwise specified.*

## Business Recommendations

Based on the analysis, several areas warrant further business investigation:

1. **Improve repeat purchasing:** Investigate barriers to second purchases and develop post-purchase engagement strategies.
2. **Engage high-value customers:** Use personalised recommendations and relevant offers to encourage repeat transactions.
3. **Re-engage at-risk repeat customers:** Evaluate targeted win-back campaigns for customers with longer periods since their last purchase.
4. **Retain high-value loyal customers:** Explore loyalty benefits and personalised customer engagement.
5. **Improve delivery experience:** Investigate late-delivery patterns and their association with lower customer review scores.
6. **Monitor category and seller performance:** Use sales and order-volume trends to support marketplace planning.

These are analytical recommendations, not tested interventions.

## Visualisations

The project currently includes the following Python-generated visualisations:

| Visualisation | File |
|---|---|
| Customer purchase segmentation | `customer_segmentation.png` |
| Monthly sales trend | `monthly_sales_trend.png` |
| Product category performance | `category_performance.png` |
| RFM customer segment distribution | `rfm_segment_distribution.png` |

All visualisations are available in the `reports/` directory.

## Repository Structure

```text
olist-ecommerce-analytics/
│
├── data/
│   └── README.md
│
├── python/
│   ├── 01_data_loading.py
│   ├── 02_data_quality.py
│   ├── 03_customer_analysis.py
│   ├── 04_exploratory_analysis.py
│   ├── 05_visualisations.py
│   ├── 06_rfm_analysis.py
│   ├── README.md
│   └── requirements.txt
│
├── reports/
│   ├── business_analysis.md
│   ├── customer_analysis.md
│   ├── data_validation.md
│   ├── exploratory_analysis.md
│   ├── rfm_analysis.md
│   ├── customer_segmentation.png
│   ├── category_performance.png
│   ├── monthly_sales_trend.png
│   ├── rfm_segment_distribution.png
│   └── rfm_customer_segments.csv
│
├── sql/
│   ├── 01_schema_creation.sql
│   ├── 02_data_validation.sql
│   ├── 03_exploratory_analysis.sql
│   ├── 04_business_analysis.sql
│   └── README.md
│
├── .env                 # Local database credentials; not committed
├── .gitignore
└── README.md
```

## Setup and Reproducibility

### Prerequisites

- PostgreSQL
- Python 3
- Git
- The original Olist dataset downloaded from Kaggle

### 1. Clone the repository

```bash
git clone https://github.com/jigyasasahni6-cmyk/olist-ecommerce-analytics.git
cd olist-ecommerce-analytics
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install Python dependencies

```bash
pip install -r python/requirements.txt
```

### 4. Configure database credentials

Create a local `.env` file in the project root with the following variables:

```text
DB_USER=your_postgresql_username
DB_PASSWORD=your_postgresql_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=your_database_name
```

Replace the example values with your local PostgreSQL configuration.

### 5. Prepare the database

- Download the Olist dataset from Kaggle.
- Follow `data/README.md` for data organisation.
- Create the PostgreSQL database.
- Execute the SQL schema and data-loading steps documented in the project.

### 6. Run the Python analysis

From the repository root, activate the virtual environment and execute the scripts as required:

```powershell
python python/01_data_loading.py
python python/02_data_quality.py
python python/03_customer_analysis.py
python python/04_exploratory_analysis.py
python python/06_rfm_analysis.py
```

The scripts connect to the configured PostgreSQL database and generate the corresponding analysis outputs and visualisations.

## Limitations

- The analysis is based on a historical dataset rather than live marketplace data.
- The dataset ends in 2018 and does not represent current marketplace performance.
- The dataset does not contain a direct churn label; no predictive churn model has been developed.
- One-time purchasing within the observation period should not be interpreted as confirmed churn.
- RFM segments are rule-based and descriptive.
- Monetary analysis uses product item prices and does not represent profit or customer lifetime value.
- Delivery and review-score relationships are observational and do not establish causation.
- An interactive Tableau dashboard remains a planned extension.

## Future Enhancements

- Develop an interactive Tableau dashboard.
- Extend the analysis with deeper seller and operational performance comparisons.
- Investigate customer retention using explicitly defined observation and outcome windows.
- Explore predictive modelling only after establishing a defensible target variable and validation strategy.
- Develop additional business-focused recommendations based on the analytical findings.

## Project Objective

This project demonstrates the practical application of relational databases, SQL querying, Python-based analysis, customer segmentation and data visualisation to solve business-oriented analytical problems.

By connecting operational data with customer behaviour and marketplace performance, the project aims to translate transactional information into meaningful, actionable business insights.