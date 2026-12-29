import json
import sqlite3
import sys
from pathlib import Path

day = sys.argv[1]
rows = json.loads(Path(f"data/raw/sales_{day}.json").read_text())
print(f"Read {len(rows)} sales")

db = sqlite3.connect("data/grocery.db")
db.execute("""
    CREATE TABLE IF NOT EXISTS raw_sales (
        sale_id TEXT PRIMARY KEY,
        sold_at TEXT,
        store_id INTEGER,
        product_id INTEGER,
        quantity INTEGER,
        unit_price_paid REAL,
        promo INTEGER
    )
""")
db.executemany("""
    INSERT OR IGNORE INTO raw_sales VALUES
    (:sale_id, :sold_at, :store_id, :product_id,
     :quantity, :unit_price_paid, :promo)
""", rows)
db.commit()

count = db.execute("SELECT COUNT(*) FROM raw_sales").fetchone()[0]
print(f"Table has {count} sales")
db.close()