import csv
import json
import os
from pathlib import Path

import psycopg
from dotenv import load_dotenv

load_dotenv()

with psycopg.connect(os.environ["DATABASE_URL"]) as db, db.cursor() as cur:
    cur.execute("""
        CREATE TABLE IF NOT EXISTS stores (
            store_id INTEGER PRIMARY KEY, name TEXT, region TEXT);
        CREATE TABLE IF NOT EXISTS products (
            product_id INTEGER PRIMARY KEY, name TEXT, category TEXT, price NUMERIC);
        CREATE TABLE IF NOT EXISTS raw_sales (
            sale_id TEXT PRIMARY KEY, sold_at TIMESTAMP, store_id INTEGER,
            product_id INTEGER, quantity INTEGER, unit_price_paid NUMERIC,
            promo INTEGER);
    """)

    for table in ["stores", "products"]:
        with open(f"{table}.csv") as f:
            for row in csv.DictReader(f):
                columns = ", ".join(row)
                marks = ", ".join(["%s"] * len(row))
                cur.execute(f"INSERT INTO {table} ({columns}) VALUES ({marks}) "
                            "ON CONFLICT DO NOTHING", list(row.values()))

    for file in Path("data/raw").glob("sales_*.json"):
        cur.executemany("""
            INSERT INTO raw_sales VALUES
            (%(sale_id)s, %(sold_at)s, %(store_id)s, %(product_id)s,
             %(quantity)s, %(unit_price_paid)s, %(promo)s)
            ON CONFLICT (sale_id) DO NOTHING
        """, json.loads(file.read_text()))

    cur.execute("SELECT COUNT(*) FROM raw_sales")
    print(f"Postgres has {cur.fetchone()[0]} sales")