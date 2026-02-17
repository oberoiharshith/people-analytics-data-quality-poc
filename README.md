# Crunchr Analytics Engineer POC (Customer Success)

This is a small end-to-end demo of what the JD describes:
- **Integrations**: scripts that ingest HRIS-style exports (CSV) from multiple systems
- **Consolidation + cleansing**: normalize into canonical tables
- **Data quality**: detect issues + produce a customer-friendly report with fix actions
- **Warehouse layer**: load clean tables into DuckDB (local, fast, zero-admin)

## Why this matches the role
- You can run it during implementation to validate customer uploads
- You can share the report with HR/IT to fix issues quickly
- You can iterate mappings per customer without changing code

## Install (what you need)
- Python 3.10+ (no other system dependencies)

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run
```bash
python -m src.pipeline --input_dir data/raw --out_dir out --db_path out/crunchr.duckdb
```

## Outputs
- `out/quality_report.md`  (ready to paste into a customer email)
- `out/exports/*.csv`      (clean consolidated tables)
- `out/crunchr.duckdb`     (warehouse file you can query)

## If this were a real customer
- Replace CSV loaders with API pulls (Workday/BambooHR/ADP) using same interface
- Add customer-specific mappings in `config/mappings.yml`
- Add dbt models on top of DuckDB/Postgres for long-term maintainability
