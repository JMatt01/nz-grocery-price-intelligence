from datetime import date

from fastapi import FastAPI

from generate import generate_sales

app = FastAPI()

COLUMNS = ["sale_id", "sold_at", "store_id", "product_id",
           "quantity", "unit_price_paid", "promo"]


@app.get("/sales")
def sales(day: date):
    rows = generate_sales(day)
    return [dict(zip(COLUMNS, row)) for row in rows]