from __future__ import annotations
import pandas as pd

KNOWN_DEPARTMENTS = {
    "Engineering","Sales","HR","Finance","Support","Marketing","Operations","Product"
}

def quality_employees(df: pd.DataFrame) -> dict:
    return {
        "row_count": int(len(df)),
        "missing_email": int((df["email"].isna() | (df["email"].astype(str).str.strip() == "")).sum()),
        "invalid_hire_date": int(df["hire_date"].isna().sum()),
        "duplicate_employee_id": int(df["employee_id"].duplicated().sum()),
        "unknown_department": int((~df["department"].isin(KNOWN_DEPARTMENTS)).sum()),
    }

def quality_compensation(df: pd.DataFrame) -> dict:
    return {
        "row_count": int(len(df)),
        "missing_salary": int(df["base_salary_usd"].isna().sum()),
        "duplicate_employee_effective_date": int(df.duplicated(subset=["employee_id","effective_date"]).sum()),
        "salary_negative_or_zero": int((df["base_salary_usd"] <= 0).sum()),
        "salary_extreme_high_ge_500k": int((df["base_salary_usd"] >= 500_000).sum()),
    }

def quality_absences(df: pd.DataFrame) -> dict:
    return {
        "row_count": int(len(df)),
        "invalid_absence_date": int(df["absence_date"].isna().sum()),
        "hours_missing": int(df["hours"].isna().sum()),
        "hours_invalid": int(((df["hours"] <= 0) | (df["hours"] > 24)).sum()),
    }

def report_md(emp: dict, comp: dict, absn: dict) -> str:
    def block(title: str, d: dict) -> str:
        lines = [f"## {title}"]
        for k, v in d.items():
            lines.append(f"- **{k}**: {v}")
        return "\n".join(lines)

    recs = """## Recommended fixes (what I’d request from the customer)
- Fill missing employee emails (identity + comms + dedup).
- Fix invalid hire dates (must be ISO `YYYY-MM-DD`).
- Confirm mapping for non-standard department values (example: `Eng` -> `Engineering`).
- Remove / explain compensation duplicates for the same employee + effective date.
- Validate salary anomalies (negative/zero/extreme values) with Payroll source.

## Implementation guardrails I’d add
- Schema validation before every load (fail fast).
- A repeatable mapping file per customer (versioned).
- A post-load quality report automatically generated and shared with CS + customer.
"""

    return "\n\n".join([
        "# Data Quality Report",
        "This report highlights issues that can break people analytics trust.",
        block("Employees", emp),
        block("Compensation", comp),
        block("Absences", absn),
        recs
    ])
