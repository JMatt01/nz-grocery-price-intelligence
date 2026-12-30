# NZ Grocery Sales Pipeline

A practice data pipeline using **synthetic** NZ grocery sales. No real retailer data is used.

## Pipeline
generate.py → main.py (FastAPI) → ingest.py → load_pg.py → Neon Postgres → SQL

## Run it
    python -m pip install -r requirements.txt
    fastapi dev main.py              # terminal 1
    python generate.py 2026-12-26    # terminal 2 (creates the store and product files)
    python ingest.py 2026-12-26
    python load_pg.py                # needs DATABASE_URL in .env

## Status
- Done: generator, API, ingestion, loading, first SQL query
- Next: cleaning, modelling, dashboard, scheduling

The generator adds some bad rows on purpose, to practise cleaning.
