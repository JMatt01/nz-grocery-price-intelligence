# NZ Grocery Sales Analysis

> 🚧 **Work in progress.** The data pipeline is working. The SQL analysis and dashboard are still being built.

A practice project for building a data pipeline and analysing supermarket sales with SQL.

**All data is synthetic.** Stores, customers, products, prices and sales patterns are made up, and no real retailer data is used.

## The data (version 2)

Three years of in-store sales, 2024 to 2026, loaded into the `v2` schema in Neon Postgres.

| Table | Rows | One row per |
|---|---|---|
| `v2.transactions` | 100,000 | receipt |
| `v2.transaction_items` | 464,399 | product on a receipt |
| `v2.products` | 30 | product |
| `v2.customers` | 1,000 | customer |
| `v2.stores` | 3 | store |

Patterns built into the generator:

- Busier weekends and a rush before Christmas, with stores closed on Christmas Day
- Seasonal demand for some products
- Different product preferences for each store
- Scheduled promotions that lift demand

Because these patterns were programmed in, any findings show that the analysis can recover them. They are not evidence about real shoppers.

## Run it

You need Python and a Postgres database. Create a `.env` file containing `DATABASE_URL=your-connection-string`, then run:

```
python -m pip install -r requirements.txt
python generate_v2.py
python load_v2.py
```

## Version 1: API pipeline

The first version is a smaller pipeline that serves daily sales through an API:

`generate.py` → `main.py` (FastAPI) → `ingest.py` → `load_pg.py` → Postgres

The queries currently in `sql/` use this version's `raw_sales` table.

## Roadmap

- [x] Generate data
- [x] Load into Postgres
- [ ] Data quality checks
- [ ] Sales, profit, basket and promotion analysis
- [ ] SQL views
- [ ] Power BI dashboard
