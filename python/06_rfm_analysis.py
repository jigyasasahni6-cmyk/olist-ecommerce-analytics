
from pathlib import Path
import os

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
import matplotlib.pyplot as plt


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
# 2. LOAD CUSTOMER PURCHASE DATA
# --------------------------------------------------

try:

    rfm_data = pd.read_sql(
        """
        SELECT
            o.order_id,
            c.customer_unique_id,
            o.order_purchase_timestamp,
            oi.price
        FROM orders o
        JOIN customers c
            ON o.customer_id = c.customer_id
        JOIN order_items oi
            ON o.order_id = oi.order_id
        WHERE o.order_status = 'delivered'
        """,
        engine
    )

    print("\nRFM CUSTOMER ANALYSIS")
    print("=" * 55)

    print("\nDATASET OVERVIEW")
    print("-" * 55)

    print(f"Delivered order-item records: {len(rfm_data):,}")
    print(
        "Unique customers:",
        f"{rfm_data['customer_unique_id'].nunique():,}"
    )

    # --------------------------------------------------
    # 3. CALCULATE RFM METRICS
    # --------------------------------------------------

    rfm_data["order_purchase_timestamp"] = pd.to_datetime(
        rfm_data["order_purchase_timestamp"]
    )

    # Reference date: one day after the latest purchase
    reference_date = (
        rfm_data["order_purchase_timestamp"].max()
        + pd.Timedelta(days=1)
    )

    # Aggregate data at customer level
    rfm = (
        rfm_data
        .groupby("customer_unique_id")
        .agg(
            last_purchase=("order_purchase_timestamp", "max"),
            frequency=("order_id", "nunique"),
            monetary=("price", "sum")
        )
        .reset_index()
    )

    # Calculate recency in days
    rfm["recency"] = (
        reference_date - rfm["last_purchase"]
    ).dt.days

    rfm["monetary"] = rfm["monetary"].round(2)

    print("\nRFM METRICS")
    print("-" * 55)

    print(rfm[[
        "customer_unique_id",
        "recency",
        "frequency",
        "monetary"
    ]].head(10).to_string(index=False))

    print("\nRFM SUMMARY")
    print("-" * 55)

    print(
        rfm[["recency", "frequency", "monetary"]]
        .describe()
        .round(2)
    )

    # --------------------------------------------------
    # 4. RFM SCORING
    # --------------------------------------------------

    # Score recency: lower recency gets a higher score
    rfm["R_score"] = pd.qcut(
        rfm["recency"].rank(method="first"),
        5,
        labels=[5, 4, 3, 2, 1]
    ).astype(int)

    # Score frequency using transparent business-based tiers
    rfm["F_score"] = pd.cut(
        rfm["frequency"],
        bins=[0, 1, 3, float("inf")],
        labels=[1, 3, 5]
    ).astype(int)

    # Score monetary value: higher spending gets a higher score
    rfm["M_score"] = pd.qcut(
        rfm["monetary"].rank(method="first"),
        5,
        labels=[1, 2, 3, 4, 5]
    ).astype(int)

    # Combine individual scores
    rfm["RFM_score"] = (
        rfm["R_score"].astype(str)
        + rfm["F_score"].astype(str)
        + rfm["M_score"].astype(str)
    )

    print("\nRFM SCORING")
    print("-" * 55)

    print(
        rfm[[
            "customer_unique_id",
            "R_score",
            "F_score",
            "M_score",
            "RFM_score"
        ]].head(10).to_string(index=False)
    )

    print("\nAVERAGE RFM SCORES")
    print("-" * 55)

    print(
        rfm[["R_score", "F_score", "M_score"]]
        .mean()
        .round(2)
    )
    # --------------------------------------------------
    # 5. CUSTOMER SEGMENTATION
    # --------------------------------------------------

    import numpy as np

    conditions = [
        (rfm["R_score"] >= 4) &
        (rfm["F_score"] == 5) &
        (rfm["M_score"] >= 4),

        (rfm["R_score"] >= 3) &
        (rfm["F_score"] >= 3),

        (rfm["R_score"] <= 2) &
        (rfm["F_score"] >= 3),

        (rfm["R_score"] >= 4) &
        (rfm["F_score"] == 1) &
        (rfm["M_score"] >= 4),

        (rfm["R_score"] <= 2) &
        (rfm["F_score"] == 1) &
        (rfm["M_score"] <= 2),

        (rfm["R_score"] >= 4) &
        (rfm["F_score"] == 1)
    ]

    segment_names = [
        "Champions",
        "Loyal Customers",
        "At-Risk Repeat Customers",
        "Promising High-Value Customers",
        "Hibernating Low-Value Customers",
        "Recent One-Time Customers"
    ]

    rfm["customer_segment"] = np.select(
        conditions,
        segment_names,
        default="Standard One-Time Customers"
    )

    print("\nSEGMENTATION VALIDATION")
    print("-" * 55)

    print(
        "Unclassified repeat customers:",
        len(
            rfm[
                (rfm["frequency"] > 1) &
                (rfm["customer_segment"] == "Standard One-Time Customers")
            ]
        )
    )

    print("\nCUSTOMER SEGMENT DISTRIBUTION")
    print("-" * 55)

    segment_summary = (
        rfm.groupby("customer_segment", observed=True)
        .agg(
            customer_count=("customer_unique_id", "count"),
            average_recency=("recency", "mean"),
            average_frequency=("frequency", "mean"),
            average_monetary=("monetary", "mean")
        )
        .sort_values("customer_count", ascending=False)
        .round(2)
    )

    segment_summary["customer_percentage"] = (
        segment_summary["customer_count"]
        / len(rfm) * 100
    ).round(2)

    print(segment_summary)
    # --------------------------------------------------
    # 6. INVESTIGATE OTHER CUSTOMERS
    # --------------------------------------------------

    other_customers = rfm[
        rfm["customer_segment"] == "Other Customers"
    ]

    print("\nOTHER CUSTOMERS: RFM SCORE COMBINATIONS")
    print("-" * 55)

    print(
        other_customers
        .groupby(
            ["R_score", "F_score", "M_score"],
            observed=True
        )
        .size()
        .reset_index(name="customer_count")
        .sort_values("customer_count", ascending=False)
        .head(15)
        .to_string(index=False)
    )

    print("\nOVERALL PURCHASE FREQUENCY DISTRIBUTION")
    print("-" * 55)

    print(
        rfm["frequency"]
        .value_counts()
        .sort_index()
        .to_string()
    )
        # --------------------------------------------------
    # 7. EXPORT RFM CUSTOMER DATASET
    # --------------------------------------------------

    output_path = PROJECT_ROOT / "reports" / "rfm_customer_segments.csv"

    rfm.to_csv(output_path, index=False)

    print("\nDATA EXPORT")
    print("-" * 55)
    print(f"RFM dataset saved to: {output_path}")
    print(f"Total customer records exported: {len(rfm):,}")

        # --------------------------------------------------
    # 8. CUSTOMER SEGMENT VISUALISATION
    # --------------------------------------------------

    chart_data = (
        rfm["customer_segment"]
        .value_counts()
        .sort_values(ascending=True)
    )

    fig, ax = plt.subplots(figsize=(12, 7))

    bars = ax.barh(
        chart_data.index,
        chart_data.values,
        edgecolor="black"
    )

    for bar, count in zip(bars, chart_data.values):
        percentage = (count / len(rfm)) * 100

        ax.text(
            bar.get_width() + 200,
            bar.get_y() + bar.get_height() / 2,
            f"{count:,} ({percentage:.2f}%)",
            va="center",
            fontsize=9
        )

    ax.set_title("Customer Segment Distribution")
    ax.set_xlabel("Number of Customers")
    ax.set_ylabel("Customer Segment")

    ax.set_xlim(0, chart_data.max() * 1.18)

    plt.tight_layout()

    chart_path = (
        PROJECT_ROOT
        / "reports"
        / "rfm_segment_distribution.png"
    )

    plt.savefig(chart_path, dpi=300, bbox_inches="tight")
    plt.close()

    print(f"\nChart saved to: {chart_path}")

finally:
    engine.dispose()
