"""
Auckland Supermarket Sales Intelligence
Synthetic in-store grocery sales generator.

Historical period: 2024-2026
Stores: 3
Products: 50 (Stage 2)
Customers: 1,000 (Stage 2)
Target transactions: 100,000

Usage:
    python generate_v2.py
"""

import csv
import random
from datetime import date, timedelta

# 1. Business configuration
START_DATE = date(2024, 1, 1)
END_DATE = date(2026, 12, 31)

RANDOM_SEED = 42

NUM_CUSTOMERS = 1_000
NUM_PRODUCTS = 50
TARGET_TRANSACTIONS = 100_000

MIN_ITEMS_PER_TRANSACTION = 1
MAX_ITEMS_PER_TRANSACTION = 8

CURRENCY = "NZD"

# 2. Stores
# Traffic weights are relative values, not actual customer counts.
# store_id, name, suburb, region, store_type, traffic_weight, average_basket_size
STORES = [
    (1, "CBD Store", "Auckland CBD", "Central", "Urban", 250, 3),
    (2, "Henderson Store", "Henderson", "West", "Suburban", 350, 5),
    (3, "Albany Store", "Albany", "North", "Suburban", 320, 5),
]

# 3. Customers (profiles come in Stage 2)
CUSTOMER_SEGMENTS = [
    "Budget-conscious",
    "Regular shopper",
    "Family household",
    "Occasional shopper",
]


def get_daily_rng(day):
    """The same date and seed always produce the same results."""
    return random.Random(f"{RANDOM_SEED}-{day}")


def get_date_range(start_date, end_date):
    """Generate every date within the period."""
    current_date = start_date
    while current_date <= end_date:
        yield current_date
        current_date += timedelta(days=1)


def write_csv(filename, header, rows):
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(header)
        writer.writerows(rows)


def export_stores():
    write_csv(
        "stores_v2.csv",
        ["store_id", "store_name", "suburb", "region", "store_type",
         "traffic_weight", "average_basket_size"],
        STORES,
    )


def generate_sales(day, n=100):
    """Placeholder: transaction generation comes in Stage 3."""
    return []


if __name__ == "__main__":
    total_days = sum(1 for _ in get_date_range(START_DATE, END_DATE))
    total_store_weight = sum(store[5] for store in STORES)

    print("=" * 45)
    print("AUCKLAND SUPERMARKET SALES INTELLIGENCE")
    print("=" * 45)
    print(f"Historical period: {START_DATE} to {END_DATE}")
    print(f"Total days: {total_days:,}")
    print(f"Stores: {len(STORES)}")
    print(f"Products planned: {NUM_PRODUCTS}")
    print(f"Customers planned: {NUM_CUSTOMERS:,}")
    print(f"Target transactions: {TARGET_TRANSACTIONS:,}")
    print(f"Currency: {CURRENCY}")

    print("\nStore traffic distribution:")
    for store in STORES:
        share = store[5] / total_store_weight * 100
        print(f"{store[1]}: {share:.1f}% (traffic weight: {store[5]})")

    export_stores()
    print("\nCreated: stores_v2.csv")
    print("Stage 1 configuration complete.")