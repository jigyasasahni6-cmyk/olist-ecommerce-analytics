
from pathlib import Path
import os

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL


# --------------------------------------------------
# 1. DATABASE CONNECTION
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]

load_dotenv(PROJECT_ROOT / ".env")

connection_url = URL.create(
    "postgresql+psycopg2",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", "5432")),
    database=os.getenv("DB_NAME"),
)

engine = create_engine(connection_url)


# --------------------------------------------------
# 2. LOAD DELIVERED ORDERS
# --------------------------------------------------

query = """
SELECT
    o.order_id,
    o.customer_id,
    c.customer_unique_id,
    o.order_purchase_timestamp
FROM orders o
JOIN customers c
    ON o.customer_id = c.customer_id
WHERE o.order_status = 'delivered'
"""

try:
    orders_df = pd.read_sql(query, engine)

    print("\nCUSTOMER ANALYSIS")
    print("=" * 50)

    print("\nDataset overview:")
    print(f"Delivered orders: {len(orders_df):,}")
    print(
        "Unique customers:",
        orders_df["customer_unique_id"].nunique()
    )

    # --------------------------------------------------
    # 3. PURCHASE FREQUENCY ANALYSIS
    # --------------------------------------------------

    customer_frequency = (
        orders_df
        .groupby("customer_unique_id")["order_id"]
        .nunique()
        .reset_index(name="total_orders")
    )

    total_customers = len(customer_frequency)

    one_time_customers = (
        customer_frequency["total_orders"] == 1
    ).sum()

    repeat_customers = (
        customer_frequency["total_orders"] > 1
    ).sum()

    repeat_percentage = (
        repeat_customers / total_customers
    ) * 100

    average_orders = customer_frequency[
        "total_orders"
    ].mean()

    print("\nPURCHASE FREQUENCY")
    print("-" * 50)

    print(f"One-time customers: {one_time_customers:,}")
    print(f"Repeat customers: {repeat_customers:,}")
    print(f"Repeat purchase rate: {repeat_percentage:.2f}%")
    print(f"Average orders per customer: {average_orders:.2f}")


    # --------------------------------------------------
    # 4. CUSTOMER PURCHASE TIMELINES
    # --------------------------------------------------

    customer_timeline = (
        orders_df
        .groupby("customer_unique_id")
        .agg(
            first_purchase=("order_purchase_timestamp", "min"),
            last_purchase=("order_purchase_timestamp", "max"),
            total_orders=("order_id", "nunique")
        )
        .reset_index()
    )

    customer_timeline["purchase_span_days"] = (
        customer_timeline["last_purchase"]
        - customer_timeline["first_purchase"]
    ).dt.days

    print("\nCUSTOMER PURCHASE TIMELINES")
    print("-" * 50)

    print(
        "Earliest first purchase:",
        customer_timeline["first_purchase"].min()
    )

    print(
        "Latest last purchase:",
        customer_timeline["last_purchase"].max()
    )

    print(
        "Average purchase span (days):",
        round(customer_timeline["purchase_span_days"].mean(), 2)
    )

    print(
        "Customers with purchases on multiple dates:",
        (
            customer_timeline["purchase_span_days"] > 0
        ).sum()
    )


    # --------------------------------------------------
    # 5. REPEAT CUSTOMER ANALYSIS
    # --------------------------------------------------

    repeat_customer_timeline = customer_timeline[
        customer_timeline["total_orders"] > 1
    ].copy()

    print("\nREPEAT CUSTOMER ANALYSIS")
    print("-" * 50)

    print(
        "Repeat customers:",
        len(repeat_customer_timeline)
    )

    print(
        "Average purchase span:",
        round(
            repeat_customer_timeline[
                "purchase_span_days"
            ].mean(),
            2
        ),
        "days"
    )

    print(
        "Median purchase span:",
        repeat_customer_timeline[
            "purchase_span_days"
        ].median(),
        "days"
    )

    print(
        "Maximum purchase span:",
        repeat_customer_timeline[
            "purchase_span_days"
        ].max(),
        "days"
    )

    print(
        "Repeat customers purchasing on multiple dates:",
        (
            repeat_customer_timeline[
                "purchase_span_days"
            ] > 0
        ).sum()
    )


    # --------------------------------------------------
    # 6. CUSTOMER FREQUENCY SEGMENTATION
    # --------------------------------------------------

    def classify_customer(orders):
        if orders == 1:
            return "One-time"
        elif orders <= 3:
            return "Occasional"
        else:
            return "Frequent"


    customer_timeline["customer_segment"] = (
        customer_timeline["total_orders"]
        .apply(classify_customer)
    )

    segment_summary = (
        customer_timeline
        .groupby("customer_segment")
        .agg(
            customer_count=("customer_unique_id", "count"),
            average_orders=("total_orders", "mean")
        )
        .reset_index()
    )

    segment_summary["customer_percentage"] = (
        segment_summary["customer_count"]
        / len(customer_timeline)
    ) * 100

    print("\nCUSTOMER SEGMENTATION")
    print("-" * 50)

    print(
        segment_summary.to_string(
            index=False,
            formatters={
                "average_orders": "{:.2f}".format,
                "customer_percentage": "{:.2f}%".format
            }
        )
    )

    # --------------------------------------------------
    # 7. CUSTOMER SEGMENTATION VISUALISATION
    # --------------------------------------------------

    import matplotlib.pyplot as plt

    chart_data = segment_summary.sort_values(
        "customer_count",
        ascending=False
    )

    plt.figure(figsize=(9, 5))

    plt.bar(
        chart_data["customer_segment"],
        chart_data["customer_count"]
    )

    plt.title("Customer Segmentation by Purchase Frequency")
    plt.xlabel("Customer Segment")
    plt.ylabel("Number of Customers")

    for index, value in enumerate(
        chart_data["customer_count"]
    ):
        plt.text(
            index,
            value + 500,
            f"{value:,}",
            ha="center"
        )

    plt.tight_layout()

    output_path = (
        PROJECT_ROOT
        / "reports"
        / "customer_segmentation.png"
    )

    plt.savefig(output_path, dpi=300, bbox_inches="tight")

    print("\nVisualisation saved to:")
    print(output_path)

    plt.show()

finally:
    engine.dispose()