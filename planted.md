# Avenora Bank: Planted Rules

## Dataset Purpose

This synthetic dataset contains 100,000 fictional financial crime investigations designed to explore performance management, investigation quality and employee workloads.

## Planted Relationships

| ID | Rule |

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
