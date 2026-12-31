"""Load the v2 CSV files into the "v2" schema in Postgres.

Usage: python load_v2.py
Safe to run again: it empties the v2 tables and reloads them.
"""
import csv
import os

import psycopg
from dotenv import load_dotenv

SCHEMA_SQL = """
CREATE SCHEMA IF NOT EXISTS v2;

CREATE TABLE IF NOT EXISTS v2.stores (
    store_id INTEGER PRIMARY KEY,
    store_name TEXT,
    suburb TEXT,
    region TEXT,
    store_type TEXT,
    traffic_weight INTEGER,
    average_basket_size INTEGER
);

CREATE TABLE IF NOT EXISTS v2.products (
    product_id INTEGER PRIMARY KEY,
    name TEXT,
    category TEXT,
    regular_price NUMERIC(10, 2),
    cost_price NUMERIC(10, 2),
    demand_weight INTEGER,
    shelf_life_days INTEGER,
    season TEXT
);

CREATE TABLE IF NOT EXISTS v2.customers (
    customer_id INTEGER PRIMARY KEY,
    customer_segment TEXT
);

CREATE TABLE IF NOT EXISTS v2.transactions (
    transaction_id TEXT PRIMARY KEY,
    transaction_date DATE,
    transaction_time TIME,
    store_id INTEGER,
    customer_id INTEGER,
    payment_method TEXT
);

CREATE TABLE IF NOT EXISTS v2.transaction_items (
    transaction_id TEXT,
    line_number INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    regular_unit_price NUMERIC(10, 2),
    unit_price_paid NUMERIC(10, 2),
    unit_cost NUMERIC(10, 2),
    is_promotion INTEGER,
    promotion_id TEXT,
    discount_rate NUMERIC(4, 2),
    line_sales NUMERIC(10, 2),
    line_cost NUMERIC(10, 2),
    gross_profit NUMERIC(10, 2),
    PRIMARY KEY (transaction_id, line_number)
);
"""

TABLES = ["stores", "products", "customers", "transactions", "transaction_items"]


def load_table(cur, table):
    with open(f"{table}_v2.csv", encoding="utf-8", newline="") as file:
        columns = ", ".join(next(csv.reader([file.readline()])))
        command = f"COPY v2.{table} ({columns}) FROM STDIN WITH (FORMAT csv)"
        with cur.copy(command) as copy:
            while chunk := file.read(65536):
                copy.write(chunk)

    cur.execute(f"SELECT COUNT(*) FROM v2.{table}")
    print(f"v2.{table}: {cur.fetchone()[0]:,} rows")


def main():
    load_dotenv()

    with psycopg.connect(os.environ["DATABASE_URL"]) as db, db.cursor() as cur:
        cur.execute(SCHEMA_SQL)
        cur.execute("TRUNCATE " + ", ".join(f"v2.{t}" for t in TABLES))

        for table in TABLES:
            print(f"Loading {table}...")
            load_table(cur, table)

    print("Done.")


if __name__ == "__main__":
    main()
