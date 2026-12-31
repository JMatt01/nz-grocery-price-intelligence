"""
Auckland Supermarket Sales Intelligence
Synthetic in-store grocery sales generator.

Historical period: 2024-2026
Stores: 3
Products: 30
Customers: 1,000 (planned)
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

# 3. Products
# product_id, name, category, regular_price, cost_price,
# demand_weight, shelf_life_days, season
PRODUCTS = [
    (1, "Milk 2L", "Dairy & eggs", 4.50, 3.30, 20, 10, "all year"),
    (2, "Cheese 1kg", "Dairy & eggs", 13.00, 9.50, 6, 60, "all year"),
    (3, "Butter 500g", "Dairy & eggs", 8.00, 6.00, 7, 90, "christmas"),
    (4, "Eggs 12pk", "Dairy & eggs", 9.50, 7.00, 10, 28, "all year"),
    (5, "White bread", "Bakery", 3.20, 2.00, 18, 5, "all year"),
    (6, "Bread rolls 6pk", "Bakery", 4.50, 2.60, 8, 3, "summer"),
    (7, "Croissants 4pk", "Bakery", 6.00, 3.40, 5, 3, "all year"),
    (8, "Bananas 1kg", "Produce", 3.50, 2.40, 16, 6, "all year"),
    (9, "Apples 1kg", "Produce", 4.80, 3.10, 10, 21, "autumn"),
    (10, "Potatoes 2kg", "Produce", 6.00, 3.80, 9, 30, "winter"),
    (11, "Tomatoes 500g", "Produce", 5.00, 3.20, 8, 7, "summer"),
    (12, "Lettuce", "Produce", 3.50, 2.10, 7, 5, "summer"),
    (13, "Chicken breast 1kg", "Meat & seafood", 15.00, 11.00, 8, 5, "summer"),
    (14, "Beef mince 500g", "Meat & seafood", 10.00, 7.50, 9, 4, "all year"),
    (15, "Sausages 1kg", "Meat & seafood", 11.00, 7.80, 6, 7, "summer"),
    (16, "Salmon fillets 300g", "Meat & seafood", 14.00, 10.50, 3, 4, "christmas"),
    (17, "Rice 1kg", "Pantry", 3.00, 2.00, 6, 365, "all year"),
    (18, "Pasta 500g", "Pantry", 2.50, 1.50, 8, 365, "all year"),
    (19, "Canned tomatoes 400g", "Pantry", 1.60, 0.90, 7, 540, "winter"),
    (20, "Soup 500g", "Pantry", 5.50, 3.50, 4, 365, "winter"),
    (21, "Coffee 200g", "Pantry", 11.00, 7.50, 4, 365, "winter"),
    (22, "Ice cream 2L", "Frozen", 8.00, 5.20, 5, 180, "summer"),
    (23, "Frozen peas 1kg", "Frozen", 4.50, 2.80, 5, 365, "all year"),
    (24, "Frozen pizza", "Frozen", 7.00, 4.60, 6, 180, "all year"),
    (25, "Soft drink 1.5L", "Beverages", 3.00, 1.80, 9, 180, "summer"),
    (26, "Orange juice 2L", "Beverages", 6.50, 4.30, 6, 30, "summer"),
    (27, "Potato chips 150g", "Snacks & confectionery", 3.00, 1.80, 9, 120, "summer"),
    (28, "Chocolate block", "Snacks & confectionery", 6.00, 3.80, 8, 270, "christmas"),
    (29, "Toilet paper 12pk", "Household", 9.00, 6.00, 4, 1825, "all year"),
    (30, "Laundry liquid 2L", "Household", 14.00, 9.50, 2, 730, "all year"),
]

NUM_PRODUCTS = len(PRODUCTS)

# 4. Customers (profiles come later)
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


def export_products():
    write_csv(
        "products_v2.csv",
        ["product_id", "name", "category", "regular_price", "cost_price",
         "demand_weight", "shelf_life_days", "season"],
        PRODUCTS,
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
    export_products()
    print("\nCreated: stores_v2.csv")
    print("Created: products_v2.csv")
    print("Stage 2 products complete.")