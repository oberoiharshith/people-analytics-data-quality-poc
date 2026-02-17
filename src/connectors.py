from __future__ import annotations
import pandas as pd
from pathlib import Path

def load_workday_employees(path: str | Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    df["source_system"] = "workday"
    return df

def load_bamboohr_compensation(path: str | Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    df["source_system"] = "bamboohr"
    return df

def load_adp_absences(path: str | Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    df["source_system"] = "adp"
    return df
