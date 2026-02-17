from __future__ import annotations
from pathlib import Path
import duckdb
import pandas as pd

def write_duckdb(db_path: str | Path, tables: dict[str, pd.DataFrame]) -> None:
    con = duckdb.connect(str(db_path))
    try:
        for name, df in tables.items():
            con.execute(f"CREATE OR REPLACE TABLE {name} AS SELECT * FROM df")
    finally:
        con.close()
