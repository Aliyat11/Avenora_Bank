# Data dictionary

| Field | Table | Definition |
|---|---|---|
| `case_id` | Cases | Unique fictional case ID |
| `analyst_id` | Both | Fictional analyst ID |
| `seniority` | Both | Junior, Mid-level or Senior |
| `experience_months` | Both | Simulated experience in months |
| `case_date` | Cases | Start date (may precede 2023) |
| `closure_date` | Cases | Completion date |
| `complexity` | Cases | Low, Medium or High |
| `complexity_points` | Cases | 1, 2 or 3 respectively |
| `days_to_close` | Cases | Calendar days between start and closure |
| `target_period` | Both | Closure month YYYY-MM |
| `monthly_target` | Both | Assigned closure count |
| `monthly_cases_closed` | Both | Actual closures in analyst-month |
| `target_met` | Both | 1 if closures meet or exceed target, else 0 |
| `training_hours` | Both | Monthly training hours; blank if missing |
| `overtime_hours` | Both | Monthly overtime hours |
| `escalation_required` | Cases | Simulated need for escalation (1/0) |
| `escalated` | Cases | Actual simulated decision (1/0) |
| `escalation_appropriate` | Cases | 1 if decision matches simulated need, else 0 |
| `qa_selected` | Cases | 1 if sampled for QA, else 0 |
| `qa_result` | Cases | Pass, Fail or Not assessed |
| `account_restricted` | Cases | 1 if restricted, else 0 |
| `restriction_hours` | Cases | Simulated restriction hours; zero if not restricted |
| `complexity_workload` | Analyst-month | Sum of complexity points in analyst-month |
