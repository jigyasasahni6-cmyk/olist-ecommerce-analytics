# Customer Behaviour and Purchase Frequency Analysis

## 1. Objective

The objective of this analysis is to understand customer purchasing behaviour using delivered orders from the Olist Brazilian E-Commerce dataset. The analysis examines purchase frequency, repeat purchasing patterns, customer timelines, and behavioural segmentation.

## 2. Dataset Scope

- Total delivered orders: 96,478
- Unique customers: 93,358
- Customer identification: `customer_unique_id`
- Order filter: `order_status = 'delivered'`

The `customer_unique_id` field was used to identify customers across orders, rather than `customer_id`, which may differ for the same customer across transactions.

## 3. Purchase Frequency Findings

| Metric | Result |
|---|---:|
| One-time customers | 90,557 |
| Repeat customers | 2,801 |
| Repeat purchase rate | 3.00% |
| Average orders per customer | 1.03 |

Approximately 97% of customers placed only one delivered order during the observed dataset period. This indicates a potential customer-retention opportunity.

However, one-time purchasing within the available observation window should not automatically be interpreted as customer churn.

## 4. Customer Purchase Timelines

| Metric | Result |
|---|---:|
| Earliest purchase timestamp | 15 September 2016 |
| Latest purchase timestamp | 29 August 2018 |
| Average purchase span across all customers | 2.63 days |
| Repeat customers' average purchase span | 87.79 days |
| Repeat customers' median purchase span | 34 days |
| Maximum repeat customer purchase span | 633 days |
| Repeat customers purchasing on multiple dates | 1,993 |

Purchase span represents the difference between a customer's first and last observed purchase timestamps. It does not represent customer lifetime or the time between consecutive purchases.

## 5. Customer Segmentation

Customers were classified according to their number of delivered orders.

| Segment | Definition | Customers | Percentage |
|---|---|---:|---:|
| One-time | 1 order | 90,557 | 97.00% |
| Occasional | 2–3 orders | 2,754 | 2.95% |
| Frequent | 4 or more orders | 47 | 0.05% |

### Business Interpretation

- **One-time customers:** The largest segment and a potential opportunity for second-purchase engagement strategies.
- **Occasional customers:** Customers who have already demonstrated repeat purchasing behaviour and may respond to relevant retention initiatives.
- **Frequent customers:** A small group that could be examined further for loyalty and customer-value patterns.

These segments are based solely on purchase frequency. They should not be interpreted as monetary-value or profitability segments.

## 6. Visualisation

The customer segmentation chart (`customer_segmentation.png`) illustrates the distribution of customers across the three purchase-frequency segments.

## 7. Limitations and Analytical Considerations

- The dataset covers a limited historical period, ending in August 2018.
- Customers with only one observed purchase cannot automatically be classified as churned.
- Purchase frequency does not independently establish customer value or profitability.
- Purchase span measures the period between first and last observed purchases, not the actual duration of customer engagement.
- The segmentation thresholds are exploratory analytical definitions.

## 8. Conclusion

The analysis identifies a customer base dominated by one-time purchasers, with a relatively small repeat-purchasing segment. This highlights a potential opportunity to investigate customer retention and repeat-purchase behaviour further.

Further analysis could combine purchase frequency with monetary value and recency to develop a more comprehensive RFM-based customer segmentation.
