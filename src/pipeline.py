from __future__ import annotations
import argparse
from pathlib import Path
from rich import print

from .connectors import load_workday_employees, load_bamboohr_compensation, load_adp_absences
from .transform import normalize_employees, normalize_compensation, normalize_absences, read_mappings
from .quality import quality_employees, quality_compensation, quality_absences, report_md
from .storage import write_duckdb

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input_dir", required=True)
    ap.add_argument("--out_dir", required=True)
    ap.add_argument("--db_path", required=True)
    ap.add_argument("--mappings", default="config/mappings.yml")
    args = ap.parse_args()

    input_dir = Path(args.input_dir)
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "exports").mkdir(parents=True, exist_ok=True)

    mappings = read_mappings(args.mappings)

    # 1) Ingest
    employees_raw = load_workday_employees(input_dir / "workday_employees.csv")
    comp_raw = load_bamboohr_compensation(input_dir / "bamboohr_compensation.csv")
    abs_raw = load_adp_absences(input_dir / "adp_absences.csv")

    # 2) Transform
    employees = normalize_employees(employees_raw, mappings)
    comp = normalize_compensation(comp_raw)
    absn = normalize_absences(abs_raw)

    # 3) Quality checks + report
    emp_q = quality_employees(employees)
    comp_q = quality_compensation(comp)
    abs_q = quality_absences(absn)

    (out_dir / "quality_report.md").write_text(report_md(emp_q, comp_q, abs_q), encoding="utf-8")

    # 4) Export clean tables
    employees.to_csv(out_dir / "exports" / "employees_clean.csv", index=False)
    comp.to_csv(out_dir / "exports" / "compensation_clean.csv", index=False)
    absn.to_csv(out_dir / "exports" / "absences_clean.csv", index=False)

    # 5) Load to DuckDB
    write_duckdb(args.db_path, {
        "employees_clean": employees,
        "compensation_clean": comp,
        "absences_clean": absn,
    })

    print("[green]Done.[/green]")
    print(f"- Quality report: {out_dir / 'quality_report.md'}")
    print(f"- Exports: {out_dir / 'exports'}")
    print(f"- DuckDB: {args.db_path}")

if __name__ == "__main__":
    main()
