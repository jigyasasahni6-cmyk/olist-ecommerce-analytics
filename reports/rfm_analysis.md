# RFM Customer Analysis & Segmentation

## 1. Project Objective

The objective of this analysis was to evaluate customer purchasing behaviour and identify customer groups based on their recency, frequency and monetary value (RFM). The analysis provides insights into customer engagement, repeat purchasing behaviour and potential retention opportunities.

## 2. Dataset Scope

- Source: Olist Brazilian E-Commerce dataset.
- Analysis population: 93,358 unique customers with at least one delivered order.
- Delivered order-item records: 110,197.
- Analysis includes delivered orders only.
- Monetary value represents product item prices and excludes freight charges.

## 3. RFM Methodology

Three customer-level metrics were calculated:

| Metric | Definition |
|---|---|
| Recency | Number of days since the customer's last delivered purchase, measured against a reference date one day after the latest purchase in the dataset. |
| Frequency | Number of distinct delivered orders placed by the customer. |
| Monetary | Total product item value purchased by the customer. |

Customers were assigned relative scores from 1 to 5 for recency and monetary value.

Frequency scoring used business-based tiers:

- 1 order: Score 1
- 2–3 orders: Score 3
- 4 or more orders: Score 5

The three scores were combined into an RFM score for customer-level comparison.

## 4. Key Findings

### Purchase Frequency

- 90,557 customers (approximately 97%) placed only one delivered order.
- 2,801 customers placed multiple delivered orders.
- Only 47 customers placed four or more delivered orders.

This indicates limited repeat purchasing within the observed dataset period.

### Customer Segmentation

| Customer Segment | Customers | Percentage |
|---|---:|---:|
| Standard One-Time Customers | 39,186 | 41.97% |
| Recent One-Time Customers | 21,657 | 23.20% |
| Hibernating Low-Value Customers | 15,236 | 16.32% |
| Promising High-Value Customers | 14,478 | 15.51% |
| Loyal Customers | 1,773 | 1.90% |
| At-Risk Repeat Customers | 996 | 1.07% |
| Champions | 32 | 0.03% |

### Important Observations

- Promising High-Value Customers represent 14,478 customers, with relatively recent purchases and average monetary value of 267.12.
- Champions represent a very small group of 32 customers, with an average frequency of approximately five orders and average monetary value of 732.39.
- At-Risk Repeat Customers consist of 996 customers, with average recency of approximately 381 days.
- The large one-time customer population indicates an opportunity to investigate repeat-purchase barriers and improve customer retention.

## 5. Business Recommendations

### Improve First-to-Second Purchase Conversion
Develop post-purchase engagement campaigns, personalised product recommendations and relevant follow-up offers to encourage one-time buyers to return.

### Engage Promising High-Value Customers
Use personalised recommendations, relevant cross-selling and loyalty incentives to encourage another purchase from customers who have demonstrated higher spending.

### Re-engage At-Risk Repeat Customers
Test targeted win-back campaigns and personalised offers for repeat customers who have not purchased recently.

### Retain Champions
Prioritise customer satisfaction, exclusive benefits and personalised engagement for the small group of frequent, high-spending customers.

### Investigate Low-Value Inactive Customers
Explore product relevance, delivery experience, pricing and customer feedback to identify potential reasons for low engagement.

## 6. Visualisation

The customer segment distribution is presented in:

`rfm_segment_distribution.png`

The chart compares the size of each customer segment and its share of the analysed customer population.

## 7. Limitations

- RFM segments are descriptive and do not constitute a predictive churn model.
- The reference date is derived from the dataset's latest purchase timestamp, not the current date.
- Customer behaviour is measured only within the available historical observation period.
- A one-time purchase does not necessarily indicate customer churn.
- RFM scores are relative to this dataset and may change when the analysis period or scoring thresholds change.
- Monetary value excludes freight charges and does not represent profit or customer lifetime value.
- Segment definitions are rule-based and should be validated against business outcomes before implementing campaigns.

## 8. Conclusion

The RFM analysis identifies a customer base dominated by one-time purchasers, alongside smaller groups of repeat, high-value and potentially inactive customers.

The findings provide a foundation for targeted customer engagement and retention strategies. Improving repeat-purchase behaviour, particularly among promising high-value customers, represents an important opportunity for further business investigation.