# Business Analysis – Olist E-Commerce Analytics

## 1. Overview

This report presents the business analysis conducted using the Olist Brazilian E-Commerce dataset. The objective was to investigate marketplace performance, product and seller contributions, customer purchasing behaviour, and delivery operations using PostgreSQL.

The analysis focuses on identifying business trends, understanding customer retention patterns, and evaluating the relationship between delivery performance and customer satisfaction.

**Tools used:** PostgreSQL, SQL, pgAdmin 4

**Dataset:** [Olist Brazilian E-Commerce Public Dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

## 2. Analysis Scope

The business analysis covers the following areas:

1. Monthly sales and revenue trends
2. Average Order Value (AOV)
3. Product category performance
4. Seller performance
5. Delivery and operational performance
6. Customer purchasing behaviour
7. Customer Recency, Frequency and Monetary (RFM) analysis
8. Delivery performance and customer reviews

All sales calculations use order item prices and represent product sales value, not profit or net payment value. Freight charges are analysed separately where applicable.

## 3. Key Business Findings

### 3.1 Monthly Sales and Revenue Trends

**Objective:** Examine how product sales and order volumes changed over time.

**Key findings:**

- November 2017 recorded the highest monthly product sales in the analysed period, amounting to 987,765.37 across 7,289 delivered orders.
- May 2018 recorded the highest monthly product sales within 2018, at 977,544.69.
- Monthly sales generally expanded substantially from the beginning of 2017 through 2018, with fluctuations across individual months.
- Sales data ends in August 2018, so the final months should not be interpreted as evidence of a sustained decline.

**Business implication:**

Monthly sales monitoring can help identify seasonal patterns, periods of increased demand, and opportunities for inventory and operational planning.

### 3.2 Average Order Value (AOV)

**Objective:** Calculate the average product sales value per delivered order.

| Metric | Result |
|---|---:|
| Delivered orders | 96,478 |
| Total product sales | 13,221,498.11 |
| Average Order Value | 137.04 |

**Key finding:**

The average delivered order generated 137.04 in product sales, excluding freight charges.

**Business implication:**

AOV can be used as a baseline for evaluating initiatives such as product bundling, cross-selling, and increasing the value of individual customer orders.

### 3.3 Product Category Performance

**Objective:** Identify product categories contributing the most to total product sales.

The following are the top-performing categories by product sales value:

| Product Category | Items Sold | Product Sales | Average Item Price |
|---|---:|---:|---:|
| Health & Beauty | 9,465 | 1,233,131.72 | 130.28 |
| Watches & Gifts | 5,859 | 1,166,176.98 | 199.04 |
| Bed, Bath & Table | 10,953 | 1,023,434.76 | 93.44 |
| Sports & Leisure | 8,431 | 954,852.55 | 113.25 |
| Computers & Accessories | 7,644 | 888,724.61 | 116.26 |
| Furniture & Decor | 8,160 | 711,927.69 | 87.25 |
| Housewares | 6,795 | 615,628.69 | 90.60 |
| Cool Stuff | 3,718 | 610,204.10 | 164.12 |
| Auto | 4,140 | 578,966.65 | 139.85 |
| Toys | 4,030 | 471,286.48 | 116.94 |

**Key findings:**

- Health & Beauty generated the highest product sales among the top 10 categories, at 1,233,131.72.
- Watches & Gifts ranked second in product sales and had the highest average item price among these categories, at 199.04.
- Bed, Bath & Table recorded the highest item volume, with 10,953 items sold.
- Furniture & Decor had the lowest average item price among the listed categories, at 87.25.

**Business implication:**

Category performance should be evaluated using both sales value and item volume. High sales volume does not necessarily translate into the highest revenue, while higher-priced categories can generate substantial sales with fewer items.

*Note: The table covers only the top 10 categories. Order counts across categories are not additive because an individual order may contain products from multiple categories.*

### 3.4 Seller Performance

**Objective:** Identify high-performing sellers using product sales, order volume, and average item price.

**Key findings:**

- The highest-ranked seller, based in Guariba, São Paulo, generated 226,987.93 in product sales across 1,148 items.
- A seller based in Lauro de Freitas, Bahia, ranked second, generating 217,940.44 from 400 items.
- This second-ranked seller recorded the highest average item price among the top 15 sellers, at 544.85.
- Another seller based in São Paulo city recorded the highest item volume in the top 15, with 1,996 items, but had a comparatively low average item price of 60.47.
- São Paulo state accounted for 12 of the 15 sellers in the results.

**Business implication:**

Seller performance should be assessed through multiple indicators, including product sales, order volume, and average item price. This provides a more balanced understanding than ranking sellers by sales alone.

*Note: This analysis covers the top 15 sellers by product sales and does not measure seller profitability or operating costs.*

### 3.5 Delivery and Operational Performance

**Objective:** Evaluate delivery reliability by comparing actual customer delivery dates with estimated delivery dates.

| Metric | Result |
|---|---:|
| Eligible delivered orders | 96,470 |
| On-time orders | 88,644 |
| Late orders | 7,826 |
| On-time delivery rate | 91.89% |
| Late delivery rate | 8.11% |
| Average purchase-to-delivery time | 12.56 days |

**Key findings:**

- Approximately 91.89% of eligible delivered orders reached customers on or before the estimated delivery date.
- Approximately 8.11% were delivered later than estimated.
- The average time between purchase and customer delivery was 12.56 days.

**Business implication:**

Although most orders were delivered within the estimated timeframe, late deliveries represent an operational improvement opportunity. Monitoring logistics performance and improving delivery estimates and customer communication may help improve the overall delivery experience.

*Note: Eight delivered orders were excluded from this calculation because required delivery or estimated-date timestamps were missing.*

### 3.6 Customer Purchasing Behaviour

**Objective:** Understand the distribution of one-time and repeat customers.

| Customer Type | Number of Customers | Percentage |
|---|---:|---:|
| One-time customers | 90,557 | 97.00% |
| Repeat customers | 2,801 | 3.00% |
| Total | 93,358 | 100.00% |

**Key findings:**

- Approximately 97% of customers placed exactly one delivered order.
- Only 3% placed more than one delivered order.
- The customer base therefore shows relatively low repeat-purchase behaviour.

**Business implication:**

The results suggest an opportunity to strengthen customer retention. Potential initiatives include targeted second-purchase incentives, personalised product recommendations, and post-purchase engagement.

Further investigation into delivery experience, product categories, seller performance, and customer reviews could help identify factors associated with repeat purchasing.

*Note: A low repeat-purchase rate is not equivalent to a 97% churn rate. It describes observed purchasing behaviour within the dataset.*

### 3.7 Customer Recency, Frequency and Monetary Analysis

**Objective:** Examine customer purchasing behaviour using RFM-style metrics.

The analysis uses:

- **Recency:** Time elapsed since the customer's most recent delivered purchase.
- **Frequency:** Number of distinct delivered orders placed by the customer.
- **Monetary:** Total product sales value generated by the customer, excluding freight.

**Key findings from the top 20 customers ranked by monetary value:**

- The highest-spending customer generated 13,440.00 from a single delivered order.
- The second-highest spender generated 7,388.00 across two delivered orders.
- Several high-spending customers had recency intervals exceeding 500 days.
- Most customers in the displayed top 20 had placed only one delivered order.
- One customer recorded four delivered orders and a total monetary value of 4,080.00.

**Business implication:**

High monetary value does not necessarily indicate customer loyalty. Customers with high historical spending but long recency intervals may represent potential re-engagement opportunities.

Combining recency, frequency, and monetary value can support more meaningful customer segmentation and targeted retention strategies.

*Note: This is an RFM-style metric analysis. Customers have not yet been assigned formal RFM scores or segments.*

### 3.8 Delivery Performance and Customer Satisfaction

**Objective:** Investigate whether delivery punctuality is associated with customer review scores.

| Metric | Late Deliveries | On-time Deliveries |
|---|---:|---:|
| Total orders | 7,826 | 88,644 |
| Orders with reviews | 7,661 | 88,163 |
| Average review score | 2.57 | 4.29 |
| Low review percentage (scores 1–2) | 53.99% | 9.19% |

**Key findings:**

- On-time deliveries received an average review score of 4.29, compared with 2.57 for late deliveries.
- Approximately 53.99% of reviewed late orders received low review scores.
- Only 9.19% of reviewed on-time orders received low review scores.
- The difference in average review scores between the two delivery categories was 1.72 points.

**Business implication:**

The results indicate a strong association between delivery punctuality and customer satisfaction.

Improving delivery reliability, monitoring logistics performance, and proactively communicating delays may help improve the customer experience.

Further investigation should consider other contributing factors, including product quality, seller performance, and customer service.

*Note: This analysis identifies an association and does not establish that delivery delays alone caused lower review scores. Review scores were aggregated at the order level.*

## 4. Overall Business Recommendations

Based on the findings, the following actions are recommended:

1. **Improve customer retention:** Investigate the low repeat-purchase rate and develop targeted campaigns to encourage second purchases.
2. **Strengthen delivery operations:** Investigate late deliveries and monitor logistics performance across sellers and regions.
3. **Monitor customer experience:** Use review scores alongside delivery metrics to identify operational issues that may affect customer satisfaction.
4. **Optimise category strategy:** Evaluate product categories using both sales value and item volume to support inventory and merchandising decisions.
5. **Evaluate seller performance holistically:** Monitor sales, order volume, average item price, and delivery reliability rather than relying on revenue alone.
6. **Develop customer segmentation:** Extend the RFM analysis into formal customer segments to support more targeted retention strategies.

## 5. Limitations

- The analysis is based on historical transactional data and does not establish causal relationships.
- Product sales value is calculated using item prices and does not represent profit, net revenue, or payment value.
- Only delivered orders are included in most business performance calculations.
- The repeat-purchase analysis measures observed purchasing behaviour, not confirmed customer churn.
- The RFM analysis identifies customer metrics but does not yet implement formal scoring or predictive segmentation.
- Delivery and review relationships may be influenced by factors beyond delivery punctuality.
- The top category and seller rankings represent selected subsets rather than the entire marketplace.

## 6. Conclusion

The SQL-based business analysis provides an overview of Olist marketplace performance across sales, categories, sellers, customer behaviour, and delivery operations.

The most notable findings include a high proportion of one-time customers, strong product sales contributions from leading categories, and a substantial difference in customer review scores between on-time and late deliveries.

These findings establish a foundation for the next stages of the project: deeper analysis using Python, customer behaviour modelling, visualisation, and actionable business recommendations.

---

**Related project files:**
- SQL business analysis: `sql/04_business_analysis.sql`
- Dataset source: [Olist Brazilian E-Commerce Public Dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)
