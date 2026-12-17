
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
# 2. LOAD DATASETS
# --------------------------------------------------

try:

    orders_df = pd.read_sql(
        "SELECT * FROM orders",
        engine
    )

    order_items_df = pd.read_sql(
        "SELECT * FROM order_items",
        engine
    )

    products_df = pd.read_sql(
        "SELECT * FROM products",
        engine
    )

    category_translation_df = pd.read_sql(
        "SELECT * FROM product_category_name_translation",
        engine
    )

    print("\nEXPLORATORY DATA ANALYSIS")
    print("=" * 55)

    print("\nDATASET OVERVIEW")
    print("-" * 55)

    print(f"Orders: {len(orders_df):,}")
    print(f"Order items: {len(order_items_df):,}")
    print(f"Products: {len(products_df):,}")


    # --------------------------------------------------
    # 3. MONTHLY SALES ANALYSIS
    # --------------------------------------------------

    print("\nMONTHLY SALES ANALYSIS")
    print("-" * 55)

    # Keep delivered orders only
    delivered_orders = orders_df[
        orders_df["order_status"] == "delivered"
    ].copy()

    # Convert purchase timestamp into monthly period
    delivered_orders["purchase_month"] = (
        delivered_orders["order_purchase_timestamp"]
        .dt.to_period("M")
    )

    # Join delivered orders with their order items
    sales_data = delivered_orders[
        ["order_id", "purchase_month"]
    ].merge(
        order_items_df[["order_id", "price"]],
        on="order_id",
        how="inner"
    )

    # Aggregate monthly sales and order volume
    monthly_sales = (
        sales_data
        .groupby("purchase_month")
        .agg(
            total_sales=("price", "sum"),
            total_orders=("order_id", "nunique")
        )
        .reset_index()
    )

    monthly_sales["total_sales"] = (
        monthly_sales["total_sales"].round(2)
    )

    print("\nMonthly sales and order volume:")
    print(monthly_sales.to_string(index=False))

    # Identify peak months
    highest_sales_month = monthly_sales.loc[
        monthly_sales["total_sales"].idxmax()
    ]

    highest_order_month = monthly_sales.loc[
        monthly_sales["total_orders"].idxmax()
    ]

    print("\nKEY FINDINGS")
    print("-" * 55)

    print(
        "Highest sales month:",
        highest_sales_month["purchase_month"],
        "| Sales:",
        highest_sales_month["total_sales"]
    )

    print(
        "Highest order volume month:",
        highest_order_month["purchase_month"],
        "| Orders:",
        highest_order_month["total_orders"]
    )


    # --------------------------------------------------
    # 4. MONTHLY SALES VISUALISATION
    # --------------------------------------------------

    import matplotlib.pyplot as plt

    months = monthly_sales["purchase_month"].astype(str)

    fig, axes = plt.subplots(2, 1, figsize=(14, 10))

    # Monthly product sales
    axes[0].plot(
        months,
        monthly_sales["total_sales"],
        marker="o"
    )
    axes[0].set_title("Monthly Product Sales Trend")
    axes[0].set_xlabel("Month")
    axes[0].set_ylabel("Product Sales")
    axes[0].tick_params(axis="x", rotation=45)
    axes[0].grid(True)

    # Monthly order volume
    axes[1].bar(
        months,
        monthly_sales["total_orders"]
    )
    axes[1].set_title("Monthly Delivered Order Volume")
    axes[1].set_xlabel("Month")
    axes[1].set_ylabel("Number of Orders")
    axes[1].tick_params(axis="x", rotation=45)
    axes[1].grid(axis="y")

    plt.tight_layout()

    chart_path = PROJECT_ROOT / "reports" / "monthly_sales_trend.png"

    plt.savefig(chart_path, dpi=300, bbox_inches="tight")
    plt.close()

    print(f"\nMonthly sales chart saved to: {chart_path}")


    # --------------------------------------------------
    # 5. PRODUCT CATEGORY ANALYSIS
    # --------------------------------------------------

    print("\nPRODUCT CATEGORY ANALYSIS")
    print("-" * 55)

    # Join order items with product details
    category_data = order_items_df.merge(
        products_df[
            ["product_id", "product_category_name"]
        ],
        on="product_id",
        how="left"
    )

    # Add English category names
    category_data = category_data.merge(
        category_translation_df,
        on="product_category_name",
        how="left"
    )

    # Use English names where available.
    # Retain the original category name if translation is missing.
    category_data["category"] = (
        category_data["product_category_name_english"]
        .combine_first(category_data["product_category_name"])
        .fillna("Unknown")
    )

    # Aggregate category performance
    category_performance = (
        category_data
        .groupby("category")
        .agg(
            total_sales=("price", "sum"),
            items_sold=("order_item_id", "count"),
            unique_orders=("order_id", "nunique")
        )
        .reset_index()
    )

    category_performance["total_sales"] = (
        category_performance["total_sales"].round(2)
    )

    # Top 10 categories by sales
    top_categories_sales = (
        category_performance
        .sort_values("total_sales", ascending=False)
        .head(10)
    )

    print("\nTOP 10 CATEGORIES BY SALES")
    print(top_categories_sales.to_string(index=False))

    # Top 10 categories by item volume
    top_categories_volume = (
        category_performance
        .sort_values("items_sold", ascending=False)
        .head(10)
    )

    print("\nTOP 10 CATEGORIES BY ITEMS SOLD")
    print(top_categories_volume.to_string(index=False))



    # --------------------------------------------------
    # 6. PRODUCT CATEGORY VISUALISATION
    # --------------------------------------------------

    fig, axes = plt.subplots(1, 2, figsize=(16, 8))

    # Improve category labels for display
    sales_labels = (
        top_categories_sales["category"]
        .str.replace("_", " ")
        .str.title()
    )

    volume_labels = (
        top_categories_volume["category"]
        .str.replace("_", " ")
        .str.title()
    )

    # Top categories by sales
    axes[0].barh(
        sales_labels[::-1],
        top_categories_sales["total_sales"][::-1]
    )

    axes[0].set_title("Top 10 Categories by Product Sales")
    axes[0].set_xlabel("Product Sales")

    # Top categories by items sold
    axes[1].barh(
        volume_labels[::-1],
        top_categories_volume["items_sold"][::-1]
    )

    axes[1].set_title("Top 10 Categories by Items Sold")
    axes[1].set_xlabel("Number of Items Sold")

    plt.tight_layout()

    category_chart_path = (
        PROJECT_ROOT / "reports" / "category_performance.png"
    )

    plt.savefig(
        category_chart_path,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    print(
        f"\nCategory performance chart saved to: "
        f"{category_chart_path}"
    )
finally:
    engine.dispose()