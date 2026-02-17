# Data Quality Report

This report highlights issues that can break people analytics trust.
These issues would currently lead to incorrect headcount, tenure, and compensation analytics in Crunchr dashboards.

## Employees
- **row_count**: 200
- **missing_email**: 8
- **invalid_hire_date**: 5
- **duplicate_employee_id**: 0
- **unknown_department**: 0

## Compensation
- **row_count**: 210
- **missing_salary**: 0
- **duplicate_employee_effective_date**: 84
- **salary_negative_or_zero**: 2
- **salary_extreme_high_ge_500k**: 1

## Absences
- **row_count**: 300
- **invalid_absence_date**: 0
- **hours_missing**: 0
- **hours_invalid**: 0

## Recommended fixes (what I’d request from the customer)
- Fill missing employee emails (identity + comms + dedup).
- Fix invalid hire dates (must be ISO `YYYY-MM-DD`).
- Confirm mapping for non-standard department values (example: `Eng` -> `Engineering`).
- Remove / explain compensation duplicates for the same employee + effective date.
- Validate salary anomalies (negative/zero/extreme values) with Payroll source.

## Implementation guardrails I’d add
- Schema validation before every load (fail fast).
- A repeatable mapping file per customer (versioned).
- A post-load quality report automatically generated and shared with CS + customer.
