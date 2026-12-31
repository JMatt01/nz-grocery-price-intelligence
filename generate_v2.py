"""
Auckland Supermarket Sales Intelligence
Synthetic in-store supermarket sales generator.

Historical period: 2024-2026
Usage:
    python generate_v2.py
"""

import csv
import random
from datetime import date, timedelta


# ==========================================
# 1. BUSINESS CONFIGURATION
# ==========================================

START_DATE = date(2024, 1, 1)
END_DATE = date(2026, 12, 31)

RANDOM_SEED = 42

NUM_CUSTOMERS = 1_000
TARGET_TRANSACTIONS = 100_000

MIN_ITEMS_PER_TRANSACTION = 1
MAX_ITEMS_PER_TRANSACTION = 8

WEEKEND_BOOST = 1.35
PRE_CHRISTMAS_BOOST = 1.25  # 18 to 24 December (assumed)


# ==========================================
# 2. STORES
# ==========================================

# store_id, name, suburb, region, store_type,
# traffic_weight, average_basket_size
STORES = [
    (1, "CBD Store", "Auckland CBD", "Central", "Urban", 250, 3),
    (2, "Henderson Store", "Henderson", "West", "Suburban", 350, 5),
    (3, "Albany Store", "Albany", "North", "Suburban", 320, 5),
]


# ==========================================
# 3. PRODUCTS
# ==========================================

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


# ==========================================
# 4. STORE PRODUCT PREFERENCES
# ==========================================

# Fictional multipliers. Unlisted products get 1.0.
STORE_PRODUCT_PREFERENCES = {
    1: {7: 1.5, 21: 1.5, 6: 1.4, 25: 1.4, 26: 1.3},          # convenience
    2: {1: 1.4, 4: 1.4, 5: 1.3, 13: 1.3, 14: 1.3,
        17: 1.3, 18: 1.3},                                    # family
    3: {2: 1.3, 23: 1.3, 24: 1.4, 29: 1.6, 30: 1.6, 17: 1.3},  # bulk
}


# ==========================================
# 5. PROMOTION CAMPAIGNS
# ==========================================

PROMOTION_CAMPAIGNS = [
    {"promotion_id": "SUMMER_BBQ", "product_ids": [6, 13, 15, 25, 27],
     "start": (12, 1), "end": (12, 24), "discount_rate": 0.10},
    {"promotion_id": "WINTER_WARMERS", "product_ids": [10, 19, 20, 21],
     "start": (6, 1), "end": (7, 31), "discount_rate": 0.15},
    {"promotion_id": "PANTRY_VALUE", "product_ids": [17, 18, 19],
     "start": (3, 1), "end": (3, 14), "discount_rate": 0.10},
]

PROMOTION_DEMAND_BOOST = 1.6


# ==========================================
# 6. CUSTOMERS
# ==========================================

# segment: probability, shopping frequency, basket adjustment
SEGMENT_PROFILES = {
    "Budget-conscious": (0.30, 1.15, 0),
    "Regular shopper": (0.35, 1.30, 0),
    "Family household": (0.20, 1.20, 1),
    "Occasional shopper": (0.15, 0.55, -1),
}


def generate_customers():
    rng = random.Random(f"{RANDOM_SEED}-customers")
    segments = list(SEGMENT_PROFILES)
    probabilities = [SEGMENT_PROFILES[s][0] for s in segments]
    customers = []

    for customer_id in range(1, NUM_CUSTOMERS + 1):
        segment = rng.choices(segments, weights=probabilities)[0]
        frequency = SEGMENT_PROFILES[segment][1] * rng.uniform(0.8, 1.2)
        customers.append({
            "customer_id": customer_id,
            "segment": segment,
            "frequency_weight": frequency,
        })

    return customers


# ==========================================
# 7. DATES AND CSV
# ==========================================

def get_date_range(start_date, end_date):
    current_date = start_date
    while current_date <= end_date:
        yield current_date
        current_date += timedelta(days=1)


def write_csv(filename, header, rows):
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(header)
        writer.writerows(rows)


def export_reference_data(customers):
    write_csv(
        "stores_v2.csv",
        ["store_id", "store_name", "suburb", "region", "store_type",
         "traffic_weight", "average_basket_size"],
        STORES,
    )
    write_csv(
        "products_v2.csv",
        ["product_id", "name", "category", "regular_price", "cost_price",
         "demand_weight", "shelf_life_days", "season"],
        PRODUCTS,
    )
    write_csv(
        "customers_v2.csv",
        ["customer_id", "customer_segment"],
        [(c["customer_id"], c["segment"]) for c in customers],
    )


def is_christmas_day(day):
    return (day.month, day.day) == (12, 25)


def get_day_weight(day):
    """Relative number of transactions expected on a date."""
    if is_christmas_day(day):
        return 0.0  # stores closed

    weight = WEEKEND_BOOST if day.weekday() in (5, 6) else 1.0

    if day.month == 12 and 18 <= day.day <= 24:
        weight *= PRE_CHRISTMAS_BOOST

    return weight


def allocate_daily_transactions():
    """Split the exact target across all open days."""
    dates = list(get_date_range(START_DATE, END_DATE))
    weights = [get_day_weight(d) for d in dates]
    total = sum(weights)

    exact = [TARGET_TRANSACTIONS * w / total for w in weights]
    counts = [int(x) for x in exact]
    remaining = TARGET_TRANSACTIONS - sum(counts)

    by_remainder = sorted(range(len(dates)),
                          key=lambda i: exact[i] - counts[i], reverse=True)
    for i in by_remainder[:remaining]:
        counts[i] += 1

    return dict(zip(dates, counts))


# ==========================================
# 8. DEMAND
# ==========================================

def get_seasonal_multiplier(product, day):
    season = product[7]
    month = day.month

    if season == "summer":
        return 1.5 if month in (12, 1, 2) else 0.85
    if season == "autumn":
        return 1.4 if month in (3, 4, 5) else 0.85
    if season == "winter":
        return 1.5 if month in (6, 7, 8) else 0.85
    if season == "christmas":
        return 1.8 if month == 12 else 0.75
    return 1.0


def get_active_promotion(product_id, day):
    for campaign in PROMOTION_CAMPAIGNS:
        start = date(day.year, *campaign["start"])
        end = date(day.year, *campaign["end"])

        if product_id in campaign["product_ids"] and start <= day <= end:
            promotion_id = f"{campaign['promotion_id']}_{day.year}"
            return promotion_id, campaign["discount_rate"]

    return None, 0.0


def generate_basket(rng, store, customer, day):
    target = store[6] + SEGMENT_PROFILES[customer["segment"]][2]
    size = round(rng.gauss(target, 1.2))
    size = max(MIN_ITEMS_PER_TRANSACTION,
               min(MAX_ITEMS_PER_TRANSACTION, size))

    available = PRODUCTS.copy()
    preferences = STORE_PRODUCT_PREFERENCES.get(store[0], {})
    basket = []

    for _ in range(size):
        weights = [
            product[5]
            * get_seasonal_multiplier(product, day)
            * preferences.get(product[0], 1.0)
            * (PROMOTION_DEMAND_BOOST
               if get_active_promotion(product[0], day)[0] else 1.0)
            for product in available
        ]
        product = rng.choices(available, weights=weights)[0]
        basket.append(product)
        available.remove(product)  # no repeated lines in a basket

    return basket


# ==========================================
# 9. TRANSACTIONS
# ==========================================

def generate_sales(day, n=100, customers=None):
    """Return (transaction_rows, item_rows) for one day."""
    if is_christmas_day(day):
        return [], []

    rng = random.Random(f"{RANDOM_SEED}-{day}")

    if customers is None:
        customers = generate_customers()

    store_weights = [s[5] for s in STORES]
    customer_weights = [c["frequency_weight"] for c in customers]
    hours = list(range(7, 22))
    hour_weights = [1, 1, 2, 3, 4, 4, 3, 3, 4, 5, 5, 4, 4, 3, 2]

    transaction_rows = []
    item_rows = []

    for number in range(1, n + 1):
        store = rng.choices(STORES, weights=store_weights)[0]
        customer = rng.choices(customers, weights=customer_weights)[0]
        hour = rng.choices(hours, weights=hour_weights)[0]
        minute = rng.randint(0, 59)
        transaction_id = f"T{day.strftime('%Y%m%d')}-{number:04d}"
        payment = rng.choices(["EFTPOS", "Credit card", "Cash"],
                              weights=[60, 25, 15])[0]

        transaction_rows.append((
            transaction_id,
            day.isoformat(),
            f"{hour:02d}:{minute:02d}:00",
            store[0],
            customer["customer_id"],
            payment,
        ))

        basket = generate_basket(rng, store, customer, day)

        for line_number, product in enumerate(basket, start=1):
            product_id = product[0]
            regular_price = product[3]
            cost_price = product[4]

            promotion_id, discount_rate = get_active_promotion(product_id, day)
            is_promotion = promotion_id is not None

            quantity = rng.choices(
                [1, 2, 3],
                weights=[60, 30, 10] if is_promotion else [78, 18, 4],
            )[0]

            price_paid = round(regular_price * (1 - discount_rate), 2)
            line_sales = round(quantity * price_paid, 2)
            line_cost = round(quantity * cost_price, 2)

            item_rows.append((
                transaction_id,
                line_number,
                product_id,
                quantity,
                regular_price,
                price_paid,
                cost_price,
                int(is_promotion),
                promotion_id,
                discount_rate,
                line_sales,
                line_cost,
                round(line_sales - line_cost, 2),
            ))

    return transaction_rows, item_rows


def export_sales(customers):
    total_transactions = 0
    total_items = 0

    with (
        open("transactions_v2.csv", "w", newline="", encoding="utf-8") as tf,
        open("transaction_items_v2.csv", "w", newline="", encoding="utf-8") as itf,
    ):
        transaction_writer = csv.writer(tf)
        item_writer = csv.writer(itf)

        transaction_writer.writerow([
            "transaction_id", "transaction_date", "transaction_time",
            "store_id", "customer_id", "payment_method",
        ])
        item_writer.writerow([
            "transaction_id", "line_number", "product_id", "quantity",
            "regular_unit_price", "unit_price_paid", "unit_cost",
            "is_promotion", "promotion_id", "discount_rate",
            "line_sales", "line_cost", "gross_profit",
        ])

        for day, target in allocate_daily_transactions().items():
            transactions, items = generate_sales(day, target, customers)
            transaction_writer.writerows(transactions)
            item_writer.writerows(items)
            total_transactions += len(transactions)
            total_items += len(items)

    return total_transactions, total_items


if __name__ == "__main__":
    customers = generate_customers()
    export_reference_data(customers)
    print("Created: stores_v2.csv, products_v2.csv, customers_v2.csv")

    print("Generating transactions and baskets...")
    total_transactions, total_items = export_sales(customers)

    print(f"Transactions generated: {total_transactions:,}")
    print(f"Product lines generated: {total_items:,}")
    print("Created: transactions_v2.csv, transaction_items_v2.csv")
    print("All data generated successfully.")