# Avenora Bank: Planted Rules

## Dataset Purpose

This synthetic dataset contains 100,000 fictional financial crime investigations designed to explore performance management, investigation quality and employee workloads.


## Planted Relationships

| ID | Rule |
|---|---|
| P01 | Investigation demand increases by 21.9% between 2023 and 2025. |
| P02 | Analyst staffing increases from 130 to 144 over the same period. |
| P03 | Higher-complexity investigations generally require more time to complete. |
| P04 | Junior analysts generally have less investigation experience than senior analysts. |
| P05 | Higher workloads increase the probability of overtime. |
| P06 | Excessive overtime increases the probability of QA failure. |
| P07 | Training may improve investigation quality regardless of seniority. |
| P08 | Higher-complexity cases are more likely to require escalation. |
| P09 | QA cases are independently selected using random sampling. |
| P10 | Monthly closure targets do not directly account for case complexity. |
| P11 | Random variation allows analysts with similar characteristics to produce different outcomes. |
| P12 | A small proportion of non-essential fields contain missing values to reflect imperfect internal records. |

## Competing Explanations

Differences in investigation quality may be associated with workload, overtime, training, experience or case complexity. Meeting a closure target will not directly determine whether an investigation passes or fails QA.

## Limitations

These relationships are simulation assumptions rather than established facts about real financial institutions. Findings can demonstrate patterns within the synthetic dataset but cannot establish real-world causation.

Random seed: 42.


## Numerical Generation Assumptions

All values below are simulation assumptions unless linked to a published anchor.

### Operating Conditions

| Parameter | Value |
|---|---|
| Random seed | 42 |
| Total investigations | 100,000 |
| Simulation period | January 2023 - December 2025 |
| Customer base in 2025 | 3,600,000 |
| Investigations in 2023 | 30,000 |
| Investigations in 2024 | 33,430 |
| Investigations in 2025 | 36,570 |
| Analysts in 2023 | 130 |
| Analysts in 2024 | 137 |
| Analysts in 2025 | 144 |

### Analyst Characteristics

| Parameter | Proposed value |
|---|---|
| Junior analysts | 50% |
| Mid-level analysts | 30% |
| Senior analysts | 20% |
| Junior monthly closure target | 20 cases |
| Mid-level monthly closure target | 22 cases |
| Senior monthly closure target | 24 cases |
| Monthly training | 0-12 hours |
| Monthly overtime | 0-40 hours |
| Excessive overtime threshold | Above 20 hours |

### Investigation Characteristics

| Parameter | Proposed value |
|---|---|
| Low-complexity cases | 45% |
| Medium-complexity cases | 35% |
| High-complexity cases | 20% |
| Low-complexity duration | 1-3 days |
| Medium-complexity duration | 2-7 days |
| High-complexity duration | 5-15 days |
| Low-complexity escalation requirement | 5% probability |
| Medium-complexity escalation requirement | 20% probability |
| High-complexity escalation requirement | 45% probability |
| QA sampling probability | 20% |
| Base QA failure probability | 5% |
| Missing training records | 2% probability |

### Quality Assurance Relationships

- Junior analyst status increases QA failure probability by 4 percentage points.
- Medium complexity increases QA failure probability by 3 percentage points.
- High complexity increases QA failure probability by 7 percentage points.
- Each overtime hour above 20 increases QA failure probability by 0.4 percentage points.
- Each training hour reduces QA failure probability by 0.3 percentage points.
- QA failure probability is restricted to between 1% and 40%.
- Target achievement does not directly affect QA failure probability.

### Measurement Definitions

Target achievement is calculated per analyst per calendar month using completed investigations.

The hidden QA failure figure is calculated using assessed investigations completed by junior analysts who achieved their monthly closure targets.

Unassessed investigations are excluded from the QA failure denominator.

QA failure does not establish that financial crime was missed.

### Limitations

These numerical relationships are deliberately planted simulation assumptions. They are not verified industry failure rates or evidence of actual employee behaviour.

Any additional generation mechanisms must be documented before dataset generation and analysis.

