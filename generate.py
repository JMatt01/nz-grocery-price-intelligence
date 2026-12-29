"""Generate made-up NZ grocery sales. Usage: python generate.py 2026-12-29"""
import csv
import random
import sys
from datetime import date

STORES = [
    # store_id, name, region
    (1, "Henderson", "West Auckland"),
    (2, "Albany", "North Shore"),
    (3, "Manukau", "South Auckland"),
]

PRODUCTS = [
    # product_id, name, category, price (made up)
    (1, "Milk 2L", "Dairy", 4.50),
    (2, "Cheese 1kg", "Dairy", 13.00),
    (3, "Butter 500g", "Dairy", 8.00),
    (4, "Bread", "Bakery", 3.20),
    (5, "Bananas 1kg", "Produce", 3.50),
    (6, "Apples 1kg", "Produce", 4.80),
    (7, "Eggs 12pk", "Chilled", 9.50),
    (8, "Chicken breast 1kg", "Meat", 15.00),
    (9, "Rice 1kg", "Pantry", 3.00),
    (10, "Coffee 200g", "Pantry", 11.00),
]


def write_csv(filename, header, rows):
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)


def generate_sales(day, n=100):
    rng = random.Random(day.toordinal())  # same date gives the same data
    if day.weekday() in (5, 6):  # Saturday or Sunday
        n = int(n * 1.5)
    rows = []
    for i in range(1, n + 1):
        store_id = rng.choice(STORES)[0]
        product_id, _, _, price = rng.choice(PRODUCTS)
        sold_at = f"{day} {rng.randint(7, 21):02d}:{rng.randint(0, 59):02d}"
        quantity = rng.randint(1, 5)
        promo = rng.random() < 0.1  # about 1 in 10 sales
        price_paid = round(price * 0.8, 2) if promo else price  # 20% off
        rows.append((f"{day}-{i:04d}", sold_at, store_id, product_id,
                     quantity, price_paid, int(promo)))

    # bad data on purpose, to test cleaning
    rows.append((f"{day}-9001", f"{day} 12:00", 1, 1, -3, 4.5, 0))    # negative quantity
    rows.append((f"{day}-9002", f"{day} 12:00", None, 1, 1, 4.5, 0))  # missing store
    rows.append(rows[0])                                              # duplicate
    return rows


if __name__ == "__main__":
    day = date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else date.today()

    write_csv("stores.csv", ["store_id", "name", "region"], STORES)
    write_csv("products.csv", ["product_id", "name", "category", "price"], PRODUCTS)
    write_csv(f"sales_{day}.csv",
              ["sale_id", "sold_at", "store_id", "product_id",
               "quantity", "unit_price_paid", "promo"],
              generate_sales(day))

    print(f"Done: stores.csv, products.csv, sales_{day}.csv")