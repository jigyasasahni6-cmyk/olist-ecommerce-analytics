
from pathlib import Path
import os

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

# Project configuration
PROJECT_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(PROJECT_ROOT / ".env")

# Database connection
connection_url = URL.create(
    "postgresql+psycopg2",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", "5432")),
    database=os.getenv("DB_NAME"),
)

engine = create_engine(connection_url)

# Tables to inspect (geolocation handled separately)
TABLES = [
    "customers",
    "order_items",
    "order_payments",
    "order_reviews",
    "orders",
    "products",
    "sellers",
    "product_category_name_translation",
]

try:
    for table in TABLES:
        print("\n" + "=" * 60)
        print(f"DATA QUALITY REPORT: {table.upper()}")
        print("=" * 60)

        df = pd.read_sql_table(table, engine)

        print("\nDimensions:", df.shape)

        print("\nColumn names:")
        print(df.columns.tolist())

        print("\nData types:")
        print(df.dtypes)

        print("\nMissing values:")
        print(df.isnull().sum())

        print("\nDuplicate rows:", df.duplicated().sum())


    # ------------------------------------------------
    # TARGETED INVESTIGATION: ORDERS
    # ------------------------------------------------

    print("\n" + "=" * 60)
    print("INVESTIGATING MISSING ORDER DATES")
    print("=" * 60)

    orders_df = pd.read_sql_table("orders", engine)

    date_columns = [
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date"
    ]

    for column in date_columns:
        print(f"\nMissing {column} by order status:")

        result = (
            orders_df.assign(is_missing=orders_df[column].isna())
            .groupby(["order_status", "is_missing"])
            .size()
            .unstack(fill_value=0)
        )

        print(result)

    # ------------------------------------------------
    # TARGETED INVESTIGATION: PRODUCTS
    # ------------------------------------------------

    print("\n" + "=" * 60)
    print("INVESTIGATING MISSING PRODUCT ATTRIBUTES")
    print("=" * 60)

    products_df = pd.read_sql_table("products", engine)

    product_columns = [
        "product_category_name",
        "product_name_lenght",
        "product_description_lenght",
        "product_photos_qty",
        "product_weight_g",
        "product_length_cm",
        "product_height_cm",
        "product_width_cm"
    ]

    print("\nMissing-value combinations:")

    print(
        products_df[product_columns]
        .isna()
        .value_counts()
        .head(15)
    )

    print("\nProducts with missing categories:")
    print(
        products_df["product_category_name"]
        .isna()
        .sum()
    )


    # ------------------------------------------------
    # INVESTIGATE DELIVERED ORDERS WITH MISSING DATES
    # ------------------------------------------------

    print("\n" + "=" * 60)
    print("DELIVERED ORDERS WITH MISSING DELIVERY DATES")
    print("=" * 60)

    anomalies = orders_df[
        (orders_df["order_status"] == "delivered")
        & (orders_df["order_delivered_customer_date"].isna())
    ]

    print("\nNumber of affected orders:", len(anomalies))
    print("\nAffected records:")
    print(
        anomalies[
            [
                "order_id",
                "order_purchase_timestamp",
                "order_approved_at",
                "order_delivered_carrier_date",
                "order_delivered_customer_date",
                "order_estimated_delivery_date"
            ]
        ].to_string(index=False)
    )

    # ------------------------------------------------
    # INVESTIGATE PRODUCTS WITH MISSING DIMENSIONS
    # ------------------------------------------------

    print("\n" + "=" * 60)
    print("PRODUCTS WITH MISSING PHYSICAL DIMENSIONS")
    print("=" * 60)

    physical_columns = [
        "product_weight_g",
        "product_length_cm",
        "product_height_cm",
        "product_width_cm"
    ]

    print(
        products_df[
            products_df[physical_columns].isna().any(axis=1)
        ].to_string(index=False)
    )


    # ------------------------------------------------
    # GEOLOCATION TABLE: STRUCTURAL ASSESSMENT
    # ------------------------------------------------

    print("\n" + "=" * 60)
    print("GEOLOCATION DATA QUALITY ASSESSMENT")
    print("=" * 60)

    # Inspect table structure
    geo_schema = pd.read_sql_query(
        text("""
            SELECT column_name, data_type
            FROM information_schema.columns
            WHERE table_schema = 'public'
              AND table_name = 'geolocation'
            ORDER BY ordinal_position
        """),
        engine
    )

    print("\nColumns and data types:")
    print(geo_schema.to_string(index=False))

    # Check total records
    geo_count = pd.read_sql_query(
        text('SELECT COUNT(*) AS total_rows FROM public.geolocation'),
        engine
    )

    print("\nTotal rows:", geo_count.iloc[0, 0])

    # Check missing values in each column
    geo_nulls = pd.read_sql_query(
        text("""
            SELECT
                COUNT(*) FILTER (
                    WHERE geolocation_zip_code_prefix IS NULL
                ) AS missing_zip,
                COUNT(*) FILTER (
                    WHERE geolocation_lat IS NULL
                ) AS missing_latitude,
                COUNT(*) FILTER (
                    WHERE geolocation_lng IS NULL
                ) AS missing_longitude,
                COUNT(*) FILTER (
                    WHERE geolocation_city IS NULL
                ) AS missing_city,
                COUNT(*) FILTER (
                    WHERE geolocation_state IS NULL
                ) AS missing_state
            FROM public.geolocation
        """),
        engine
    )

    print("\nMissing values:")
    print(geo_nulls.to_string(index=False))

    # Check duplicate records
    geo_duplicates = pd.read_sql_query(
        text("""
            SELECT COUNT(*) AS duplicate_rows
            FROM (
                SELECT
                    geolocation_zip_code_prefix,
                    geolocation_lat,
                    geolocation_lng,
                    geolocation_city,
                    geolocation_state
                FROM public.geolocation
                GROUP BY
                    geolocation_zip_code_prefix,
                    geolocation_lat,
                    geolocation_lng,
                    geolocation_city,
                    geolocation_state
                HAVING COUNT(*) > 1
            ) AS duplicates
        """),
        engine
    )

    print("\nDuplicate combinations:", geo_duplicates.iloc[0, 0])
finally:
    engine.dispose()
