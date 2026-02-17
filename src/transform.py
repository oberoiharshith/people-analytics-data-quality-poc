from __future__ import annotations
import pandas as pd
from pathlib import Path
import yaml

def read_mappings(mappings_path: str | Path) -> dict:
    with open(mappings_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}

def normalize_employees(employees: pd.DataFrame, mappings: dict) -> pd.DataFrame:
    df = employees.copy()

    for c in ["first_name","last_name","email","department","location","job_level","manager_employee_id"]:
        if c in df.columns:
            df[c] = df[c].astype(str).str.strip()

    dept_map = mappings.get("department_map") or {}
    if dept_map and "department" in df.columns:
        df["department"] = df["department"].replace(dept_map)

    df["hire_date"] = pd.to_datetime(df.get("hire_date"), errors="coerce").dt.date
    term = df.get("termination_date")
    if term is not None:
        df["termination_date"] = pd.to_datetime(term.replace({"": None}), errors="coerce").dt.date
    else:
        df["termination_date"] = pd.NaT

    cols = [
        "employee_id","first_name","last_name","email","department","location","job_level",
        "manager_employee_id","hire_date","termination_date","source_system"
    ]
    return df[cols]

def normalize_compensation(comp: pd.DataFrame) -> pd.DataFrame:
    df = comp.copy()
    df["effective_date"] = pd.to_datetime(df["effective_date"], errors="coerce").dt.date
    df["base_salary_usd"] = pd.to_numeric(df["base_salary_usd"], errors="coerce")
    return df[["employee_id","effective_date","base_salary_usd","currency","source_system"]]

def normalize_absences(absences: pd.DataFrame) -> pd.DataFrame:
    df = absences.copy()
    df["absence_date"] = pd.to_datetime(df["absence_date"], errors="coerce").dt.date
    df["hours"] = pd.to_numeric(df["hours"], errors="coerce")
    return df[["employee_id","absence_date","absence_type","hours","source_system"]]
