# Avenora Bank — synthetic data card

All records are fictional and AI-assisted. No personal data. Seed 42. Run `python generate.py` from the repository root, then `python validate.py`. See requirements.txt and validation-report.md for versions. Main table: 100,000 completed cases, January 2023–December 2025 by closure date; monthly table: 4,932 analyst-months. Join on analyst_id and target_period. Use monthly table for employee-period measures to avoid repeated counting.

## Anchors
- FCA (2024), Starling Bank financial crime controls press release: 3.6 million customers, used as company-level metadata, not generated customers. https://www.fca.org.uk/news/press-releases/fca-fines-starling-bank-failings-financial-crime-systems-and-controls
- FCA (2021), REP-CRIM 2017–2020: proposed 21.9% reporting growth and approximately 10.8% staffing growth, mapped to closure counts and analyst counts. https://www.fca.org.uk/data/financial-crime-analysis-firms-2017-2020
- Source figures require independent student verification; see evidence/real-world-anchors.md.

## Method and limitations
See planted.md for pre-analysis rules. Random allocation, complexity, training, overtime, escalation and QA are simulated. Annual closures 30,000/33,430/36,570; staff 130/137/144. Staffing growth rounds to 10.8%. Missing training retained. QA selection random; unassessed cases excluded from QA denominator. Escalation correctness is simulated, not actual review. Seniority fixed; experience increases even for later entrants. Closed cases proxy demand; no open cases or backlog, actual employee silence, confirmed crime or causal effects are measured. No external dataset licence applies to these generated records. The generator is reconstructed from the conversation code; compare against committed version before claiming exact reproduction.
