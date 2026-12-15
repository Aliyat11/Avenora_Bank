
import numpy as np
import pandas as pd
from pathlib import Path
import calendar

# Avenora Bank - Fictional Synthetic Dataset
# All employee and investigation records are fictional.

SEED = 42
rng = np.random.default_rng(SEED)

ANCHORS = {
    "customers_2025": 3600000,
    "investigation_growth": 0.219,
    "staffing_growth": 0.108
}

YEARLY_CASES = {
    2023: 30000,
    2024: 33430,
    2025: 36570
}

YEARLY_STAFF = {
    2023: 130,
    2024: 137,
    2025: 144
}

OUTPUT = Path(__file__).resolve().parent / "data"
OUTPUT.mkdir(exist_ok=True)

# 1. Create fictional analysts

analysts = pd.DataFrame({
    "analyst_id": [
        f"A{i:03d}" for i in range(1, 145)
    ],
    "seniority": rng.choice(
        ["Junior", "Mid-level", "Senior"],
        size=144,
        p=[0.50, 0.30, 0.20]
    )
})

experience_ranges = {
    "Junior": (1, 18),
    "Mid-level": (19, 48),
    "Senior": (49, 120)
}

analysts["initial_experience"] = [
    rng.integers(
        experience_ranges[level][0],
        experience_ranges[level][1] + 1
    )
    for level in analysts["seniority"]
]

targets = {
    "Junior": 20,
    "Mid-level": 22,
    "Senior": 24
}

# 2. Generate monthly investigation records

case_records = []
monthly_records = []
case_number = 1

for year, annual_cases in YEARLY_CASES.items():

    active = analysts.iloc[:YEARLY_STAFF[year]]

    monthly_counts = rng.multinomial(
        annual_cases,
        np.repeat(1 / 12, 12)
    )

    for month, total_cases in enumerate(
        monthly_counts, start=1
    ):

        period = f"{year}-{month:02d}"

        # Allocate cases with random workload variation
        weights = rng.lognormal(
            mean=0, sigma=0.25, size=len(active)
        )

        allocations = rng.multinomial(
            total_cases, weights / weights.sum()
        )

        for (_, analyst), closed in zip(
            active.iterrows(), allocations
        ):

            analyst_id = analyst["analyst_id"]
            seniority = analyst["seniority"]
            target = targets[seniority]

            experience = (
                analyst["initial_experience"]
                + (year - 2023) * 12
                + month - 1
            )

            training = int(rng.integers(0, 13))

            complexities = rng.choice(
                ["Low", "Medium", "High"],
                size=closed,
                p=[0.45, 0.35, 0.20]
            )

            points = {
                "Low": 1,
                "Medium": 2,
                "High": 3
            }

            workload = sum(
                points[c] for c in complexities
            )

            overtime = int(np.clip(
                round(
                    6
                    + 0.9 * (workload - 30)
                    + rng.normal(0, 5)
                ),
                0, 40
            ))

            target_met = int(closed >= target)

            recorded_training = (
                np.nan
                if rng.random() < 0.02
                else training
            )

            monthly_records.append({
                "analyst_id": analyst_id,
                "target_period": period,
                "seniority": seniority,
                "experience_months": experience,
                "monthly_target": target,
                "monthly_cases_closed": closed,
                "target_met": target_met,
                "training_hours": recorded_training,
                "overtime_hours": overtime,
                "complexity_workload": workload
            })

            for complexity in complexities:

                duration_ranges = {
                    "Low": (1, 3),
                    "Medium": (2, 7),
                    "High": (5, 15)
                }

                low, high = duration_ranges[complexity]

                days = int(
                    rng.integers(low, high + 1)
                )

                last_day = calendar.monthrange(
                    year, month
                )[1]

                closure_date = pd.Timestamp(
                    year=year,
                    month=month,
                    day=int(rng.integers(1, last_day + 1))
                )

                case_date = (
                    closure_date
                    - pd.Timedelta(days=days)
                )

                # 3. Escalation decisions

                escalation_prob = {
                    "Low": 0.05,
                    "Medium": 0.20,
                    "High": 0.45
                }

                escalation_required = (
                    rng.random()
                    < escalation_prob[complexity]
                )

                decision_accuracy = {
                    "Junior": 0.88,
                    "Mid-level": 0.93,
                    "Senior": 0.96
                }

                correct_decision = (
                    rng.random()
                    < decision_accuracy[seniority]
                )

                escalated = (
                    escalation_required
                    if correct_decision
                    else not escalation_required
                )

                # 4. Quality assurance

                failure_probability = 0.05

                if seniority == "Junior":
                    failure_probability += 0.04

                if complexity == "Medium":
                    failure_probability += 0.03

                if complexity == "High":
                    failure_probability += 0.07

                failure_probability += (
                    max(0, overtime - 20) * 0.004
                )

                failure_probability -= (
                    training * 0.003
                )

                failure_probability = np.clip(
                    failure_probability, 0.01, 0.40
                )

                qa_selected = rng.random() < 0.20

                if qa_selected:
                    qa_result = (
                        "Fail"
                        if rng.random()
                        < failure_probability
                        else "Pass"
                    )
                else:
                    qa_result = "Not assessed"

                # 5. Customer account restrictions

                restriction_probability = {
                    "Low": 0.05,
                    "Medium": 0.15,
                    "High": 0.35
                }

                restricted = (
                    rng.random()
                    < restriction_probability[complexity]
                )

                restriction_hours = (
                    int(rng.integers(1, days * 24 + 1))
                    if restricted
                    else 0
                )

                # 6. Save investigation record

                case_records.append({
                    "case_id": f"INV{case_number:06d}",
                    "analyst_id": analyst_id,
                    "seniority": seniority,
                    "experience_months": experience,
                    "case_date": case_date.strftime(
                        "%Y-%m-%d"
                    ),
                    "closure_date": closure_date.strftime(
                        "%Y-%m-%d"
                    ),
                    "complexity": complexity,
                    "complexity_points": points[complexity],
                    "days_to_close": days,
                    "target_period": period,
                    "monthly_target": target,
                    "monthly_cases_closed": closed,
                    "target_met": target_met,
                    "training_hours": recorded_training,
                    "overtime_hours": overtime,
                    "escalation_required": int(
                        escalation_required
                    ),
                    "escalated": int(escalated),
                    "escalation_appropriate": int(
                        correct_decision
                    ),
                    "qa_selected": int(qa_selected),
                    "qa_result": qa_result,
                    "account_restricted": int(restricted),
                    "restriction_hours": restriction_hours
                })

                case_number += 1

# 7. Create datasets

investigations = pd.DataFrame(case_records)
analyst_monthly = pd.DataFrame(monthly_records)

# 8. Basic structural validation

assert len(investigations) == 100000
assert investigations["case_id"].is_unique

assert not analyst_monthly.duplicated(
    ["analyst_id", "target_period"]
).any()

assert (
    analyst_monthly["monthly_cases_closed"].sum()
    == len(investigations)
)

# 9. Export CSV files

investigations.to_csv(
    OUTPUT / "investigations.csv",
    index=False
)

analyst_monthly.to_csv(
    OUTPUT / "analyst_monthly.csv",
    index=False
)

print("Dataset generation complete.")
print("Investigation records:", len(investigations))
print("Analyst-month records:", len(analyst_monthly))
print("Files saved to:", OUTPUT)
