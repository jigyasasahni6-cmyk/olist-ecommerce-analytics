from pathlib import Path
import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

# Locate the project root
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Load database credentials
load_dotenv(PROJECT_ROOT / ".env")

# Build the PostgreSQL connection
connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", "5432")),
    database=os.getenv("DB_NAME"),
)

engine = create_engine(connection_url)

# Test the connection
try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT version();"))
        print("Connection successful!")
        print(result.fetchone()[0])

except Exception as error:
    print("Connection failed.")
    print(error)

finally:
    engine.dispose()


from pathlib import Path
import os

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

# 1. Locate project root
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# 2. Load database credentials
load_dotenv(PROJECT_ROOT / ".env")

# 3. Create database connection
connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", "5432")),
    database=os.getenv("DB_NAME"),
)

engine = create_engine(connection_url)

# 4. List of Olist tables
TABLES = [
    "customers",
    "geolocation",
    "order_items",
    "order_payments",
    "order_reviews",
    "orders",
    "products",
    "sellers",
    "product_category_name_translation",
]

# 5. Check table availability and row counts
try:
    with engine.connect() as connection:
        print("DATABASE CONNECTION SUCCESSFUL!\n")
        for table in TABLES:
            query = text("""
                SELECT COUNT(*)
                FROM information_schema.tables
                WHERE table_schema = 'public'
                AND table_name = :table_name
            """)

            exists = connection.execute(
                query, {"table_name": table}
            ).scalar()

            if exists:
                count = connection.execute(
                    text(f'SELECT COUNT(*) FROM public."{table}"')
                ).scalar()

                print(f"{table}: {count:,} rows")
            else:
                print(f"{table}: TABLE NOT FOUND")

except Exception as error:
    print("Error:", error)

finally:
    engine.dispose()
