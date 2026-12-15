
#  Avenora Bank | RiskVoice Pro



## The Hidden Cost of Growth: Performance Pressure, Employee Silence and Investigation Quality in Digital Banking


> Avenora Bank is a fictional digital bank. RiskVoice Pro is an academic decision-support prototype, not an operational banking or confidential reporting service.


---

## 1. 📖 Project Overview

Avenora Bank is a fictional digital bank providing online banking, international payments and money transfer services.

As the company grows, its financial crime department faces increasing investigation volumes. Management uses monthly case-closure targets to measure employee performance. However, these targets may conceal problems with investigation quality, employee workloads and the difficulties experienced by junior analysts.

This project explores how leadership decisions, organisational culture and performance management can influence investigation quality within a growing FinTech organisation.

RiskVoice Pro was developed to make these issues more visible, give junior analysts a voice and support evidence-based leadership decisions.

### Leadership Decision

**Decision Owner:** Head of Financial Crime

Should Avenora Bank replace volume-based case-closure targets for junior financial crime analysts with a Quality-First Performance Framework?

### Research Question

To what extent do volume-based performance targets conceal investigation quality issues among junior financial crime analysts at Avenora Bank?

### Original Hunch

The original hunch is documented in [hunch.md](hunch.md).

The project tests this hunch against synthetic evidence rather than assuming it is correct.

---

## 2. 📊 Dataset and Methodology

The project uses a synthetic financial crime dataset generated using Python and published financial crime and banking statistics as contextual anchors.

| Dataset Information | Value |
|---|---:|
| Financial crime investigations | 100,000 |
| Analyst-month records | 4,932 |
| QA-assessed investigations | 19,843 |
| Overall QA coverage | 19.84% |
| Investigation period | 2023–2025 |
| Random seed | 42 |
| Fictional customer base | 3.6 million |
| Investigation volume growth | 21.9% |
| Simulated staffing growth | 10.8% |

### Annual Investigation Volumes

| Year | Investigations |
|---|---:|
| 2023 | 30,000 |
| 2024 | 33,430 |
| 2025 | 36,570 |
| **Total** | **100,000** |

The dataset includes:

- Analyst seniority and experience
- Monthly closure targets
- Target achievement
- Investigation complexity
- Investigation completion times
- Training hours
- Overtime hours
- Escalation decisions
- Quality assurance outcomes
- Customer account restrictions

### Data Transparency

The assumptions and relationships used to generate the dataset were documented before analysis.

- [Original Hunch](hunch.md)
- [Planted Relationships](planted.md)
- [Data Card](data/data-card.md)
- [Data Dictionary](data/data-dictionary.md)
- [Validation Report](data/validation-report.md)
- [Fictional Source Record](evidence/source-record.md)

QA selection is simulated randomly. Only investigations that underwent quality assurance are included when calculating QA failure rates.

Monthly target achievement is calculated by comparing completed investigations with the assigned target for each analyst-month.

Missing training values were retained rather than incorrectly treated as zero.

---

## 3. 🔍 Key Findings

| Finding | Numerical Evidence |
|---|---|
| QA failure rate among junior analysts meeting targets | **12.03%** |
| QA failure rate among junior analysts not meeting targets | 8.79% |
| QA failure among target achievers with excessive overtime | 13.91% |
| QA failure among target achievers without excessive overtime | 10.41% |
| Target achievement in higher-complexity analyst-months | 47.01% |
| Target achievement in lower-complexity analyst-months | 51.36% |

### The Hidden Figure

Junior analysts who achieved their monthly closure targets recorded 802 QA failures across 6,665 assessed investigations.

**802 ÷ 6,665 × 100 = 12.03%**

This compares with a QA failure rate of 8.79% among junior analysts who did not meet their targets.

**Difference: 3.24 percentage points.**

### Source and Filters

- Source: `data/investigations.csv`
- Seniority: Junior
- Target achievement: Met
- QA selection: Assessed investigations only
- Period: January 2023–December 2025

The findings challenge the fictional management claim that meeting closure targets demonstrates effective performance without compromising investigation quality.

However, overtime, training and case complexity must also be considered as competing explanations.

The synthetic evidence identifies associations rather than establishing causation. It does not prove that employees are afraid to speak up or that financial crime was missed.

---

## 4. ✅ Independent Verification

Selected Python analysis results were independently verified using Microsoft Excel and manual inspection of raw investigation records.

| Check | Method | Result |
|---|---|---|
| IC01 | Excel filtering and manual calculation | 802/6,665 = 12.03% |
| IC02 | Recalculation of monthly target achievement | 4,932 matches, zero mismatches |
| IC03 | Manual inspection of analyst A002, January 2023 | 16 investigations, three QA passes, zero failures |

All three independent numerical checks matched the Python analysis.

Supporting screenshots and verification evidence are available in the `evidence/` folder.

The saved numerical outputs are available in [analysis-results.json](analysis-results.json).

---

## 5. 💻 RiskVoice Pro

RiskVoice Pro is an interactive leadership intelligence and decision-support application designed to reveal issues that traditional productivity reports may overlook.

![RiskVoice Landing Page](tests/landing.png)

### Application Features

| Feature | Purpose |
|---|---|
| 📊 Management Intelligence | Compare investigation quality and productivity |
| 👥 Employee Intelligence | Explore employee workloads, training, overtime and complexity |
| 💬 Speak Up Portal | Demonstrate an independent employee concern-reporting route |
| 🛡️ Customer Protection | Monitor prolonged customer account restrictions |
| 🎯 Board Simulator | Explore the proposed Quality-First Performance Framework |
| 🔎 Evidence Lab | Inspect numerical findings and access synthetic datasets |
| 🌙 Dark and Light Modes | Improve accessibility and user experience |
| 📱 Responsive Design | Support desktop and mobile layouts |

### Management Intelligence

Allows management to examine investigation quality alongside productivity rather than relying solely on closure targets.

### Employee Intelligence

Provides employees with greater visibility of workload, case complexity and investigation quality.

The intended reporting design uses aggregated results rather than individual employee rankings. Small groups are suppressed where applicable.

### Speak Up Portal

Demonstrates how employees could raise concerns outside their immediate management team.

The prototype includes simulated concern submission and reference tracking.

### Customer Protection

Highlights prolonged account restrictions and supports the proposed independent review of restrictions exceeding 48 hours.

### Board Simulator

Allows decision-makers to explore the proposed weighted performance framework.

### Evidence Lab

Provides access to synthetic datasets, numerical findings, methodology and supporting evidence.

---

## 6. 🧠 Leadership, Culture and Human Factors

The application design is informed by four theoretical perspectives.

| Theory | Application to RiskVoice |
|---|---|
| Taylor's Scientific Management | Examines the benefits and limitations of numerical productivity targets |
| Goodhart's Law | Highlights the risks of manipulating performance measures |
| Edmondson's Psychological Safety | Supports an independent employee concern-reporting route |
| Sweller's Cognitive Load Theory | Supports monitoring of workload and investigation complexity |

### Stakeholders

**Internal stakeholder:** Junior financial crime analysts.

**External stakeholder:** Digital banking customers.

### The Missing Voice

Junior analysts may have limited influence over the targets used to assess their performance.

RiskVoice addresses this through employee-facing information and a simulated independent concern-reporting route.

These features are informed by the fictional stakeholder statements documented in the source record.

### Published Case Comparison

The primary published case is the FCA's 2024 Starling Bank final notice, which illustrates the risks of financial crime controls failing to keep pace with organisational growth.

The Wells Fargo sales practices investigation provides a supporting comparison for the risks associated with target-driven behaviour.

Neither case establishes that the fictional mechanisms explored at Avenora Bank occurred at those institutions.

---

## 7. 🎯 Quality-First Performance Framework

The proposed framework balances investigation quality with operational efficiency.

| Performance Measure | Weight |
|---|---:|
| Investigation Quality | 60% |
| Complexity-Adjusted Productivity | 25% |
| Appropriate Risk Escalation | 15% |
| **Total** | **100%** |

### Investigation Quality

Measured using the percentage of independently assessed investigations that pass quality assurance.

### Complexity-Adjusted Productivity

Completed investigations are weighted according to difficulty and compared with an assigned workload target.

| Complexity | Proposed Weight |
|---|---:|
| Low | 1 |
| Medium | 2 |
| High | 3 |

### Appropriate Risk Escalation

Measured using independently assessed escalation decision accuracy, including appropriate decisions not to escalate.

### Safeguards Against Metric Manipulation

- Independent investigation complexity classification
- Monitoring of case allocation
- Independent quality assurance reviews
- Assessment of escalation accuracy rather than escalation volume
- Monitoring of investigation backlogs and closure times
- Independent employee concern reporting

The proposed weights are illustrative pilot assumptions rather than statistically proven optimal values.

---

## 8. ⚖️ Board Recommendation

**Approve a controlled pilot of the Quality-First Performance Framework rather than immediate department-wide implementation.**

The proposed pilot would allow Avenora Bank to assess whether the framework improves investigation quality while maintaining operational efficiency.

### Recommended Actions

| Action | Responsible Owner |
|---|---|
| Pilot the Quality-First Performance Framework | Head of Financial Crime and QA Manager |
| Introduce an independent employee concern route | Head of Compliance |
| Monitor prolonged customer account restrictions | Head of Customer Operations |

### Stakeholder Request Refused

The fictional customer request for automatic removal of account restrictions after 48 hours was rejected.

Instead, the project recommends independent reviews of prolonged restrictions and clearer customer communication where legally permitted.

### Main Risk

Prioritising investigation quality could reduce productivity and increase investigation backlogs.

### Reversing Finding

The recommendation would be reversed if a controlled pilot using real operational data increased investigation backlogs without improving QA pass rates compared with the existing performance system.

---

## 9. 🧪 Application Testing

RiskVoice Pro underwent automated testing to assess numerical accuracy, functionality and usability.

The supplied test log records 13 tests passing on their final recorded runs.

| Test | Final Recorded Result |
|---|---|
| Hidden QA figure accuracy | Pass |
| Investigation and QA totals | Pass |
| Employee dashboard | Pass |
| Simulated concern reporting | Pass |
| Performance calculator | Pass |
| Invalid input validation | Pass |
| Customer restriction monitoring | Pass |
| Year filtering | Pass |
| Landing page dark mode | Pass |
| Dashboard dark mode | Pass |
| Training and complexity evidence | Pass |
| Evidence explorer | Pass |
| Mobile responsiveness | Pass |

An initial rounding issue in the performance calculator was identified and corrected during development.

### Testing Evidence

- [Test Log](tests/test-log.md)
- [Original Browser Tests](tests/browser_test.py)
- [Upgrade Tests](tests/test_upgrade.py)
- [Dashboard Screenshot](tests/dashboard.png)
- [Dark Mode Dashboard](tests/dashboard-dark.png)
- [Landing Page](tests/landing.png)
- [Dark Mode Landing Page](tests/landing-dark.png)

Automated testing used embedded data and simulated browser storage because navigation was restricted in the testing environment.

Live GitHub Pages navigation, file downloads, theme persistence and concern-reference persistence require separate manual verification.

---

## 10. 📁 Repository Structure

| File or Folder | Description |
|---|---|
| `index.html` | RiskVoice landing page |
| `app.html` | Interactive application |
| `logo.svg` | Avenora Bank logo |
| `summary.json` | Precomputed application data |
| `analysis-results.json` | Saved numerical findings |
| `generate.py` | Synthetic dataset generation |
| `validate.py` | Dataset validation |
| `analyse.py` | Original data analysis |
| `analyse-evidence.py` | Supporting evidence analysis |
| `build_summary.py` | Application summary generation |
| `requirements.txt` | Python dependencies |
| `hunch.md` | Original research hunch |
| `planted.md` | Pre-analysis assumptions |
| `data/` | Synthetic datasets and documentation |
| `evidence/` | Source record and independent verification |
| `tests/` | Testing scripts, results and screenshots |
| `ai-log/` | AI assistance and verification evidence |
| `dead-ends/` | Abandoned approaches and development evidence, where recorded |
| `README-RiskVoice.md` | Technical deployment instructions |
| `README.md` | Main project documentation |

---

## 11. ⚙️ Technologies Used

- Python
- Pandas
- NumPy
- HTML5
- CSS3
- JavaScript
- JSON
- Microsoft Excel
- Playwright
- Chromium
- GitHub
- GitHub Pages

### Running the Application Locally

Clone the repository:

```bash
git clone https://github.com/Aliyat11/Avenora_Bank.git
```

Navigate to the project folder:

```bash
cd Avenora_Bank
```

Start a local web server:

```bash
python -m http.server 8000
```

Open the following address in a web browser:

```text
http://localhost:8000/
```

### Reproducing the Analysis

Install the required Python dependencies:

```bash
python -m pip install -r requirements.txt
```

Validate the existing dataset:

```bash
python validate.py
```

Run the supporting analysis:

```bash
python analyse-evidence.py
```

Generate the application summary:

```bash
python build_summary.py
```

The synthetic dataset can be regenerated in a separate working copy using:

```bash
python generate.py
```

The original submitted datasets and saved outputs should be preserved before regeneration.

### Running Automated Tests

```bash
python -m pip install playwright
python tests/browser_test.py
python tests/test_upgrade.py
```

The test scripts use a Linux Chromium executable located at `/usr/bin/chromium`. This path may need to be adapted for other operating systems.

Run the tests in a working copy because they may update the test log and screenshots.

---

## 12. 🔐 Privacy and Ethical Considerations

All employee, customer and investigation records used in this project are synthetic.

- No real personal information was collected.
- No confidential banking information was used.
- All employee and customer statements are fictional.
- Analyst identifiers do not represent real individuals.
- The application is an academic prototype.
- The Speak Up feature stores demonstration information locally in the browser.

The concern-reporting feature does not send information to an actual compliance team or provide secure confidential reporting.

Users should not enter real personal, employee or banking information.

---

## 13. ⚠️ Project Limitations

Although the synthetic dataset allows potential leadership and organisational issues to be explored, the findings cannot establish real-world causation.

The project cannot directly establish:

- Whether employees are genuinely afraid to speak up.
- Whether performance pressure causes investigation failures.
- Whether financial crime was missed.
- Whether the proposed framework would reduce operational costs.
- Whether employee satisfaction would improve.
- Whether the framework would be effective in a real financial institution.

Independently reproducing a calculation does not independently validate the assumptions used to generate the data.

Further research, genuine stakeholder feedback and a controlled pilot using actual operational data would be required before implementation.

---

## 14. 🤖 Use of Artificial Intelligence

Artificial intelligence was used to support:

- Project planning and idea development
- Synthetic dataset generation
- Python development
- Data analysis
- Application design and development
- Automated testing
- Written documentation and editing

AI-generated suggestions and numerical findings were reviewed using lecturer feedback, independent Excel checks and manual inspection of selected investigation records.

Not all AI suggestions were accepted. Some approaches were rejected or modified when they did not meet the requirements of the project.

Further information is available in the `ai-log/` folder and the submitted Evidence Appendix.

---

## 15. 📚 References

- Financial Conduct Authority (2024). [Starling Bank Limited Final Notice](https://www.fca.org.uk/publication/final-notices/starling-bank-limited-2024.pdf).

- Financial Conduct Authority (2021). [Financial Crime: Analysis of Firms' 2017–2020 REP-CRIM Data](https://www.fca.org.uk/data/financial-crime-analysis-firms-2017-2020).

- Wells Fargo (2017). [Independent Directors' Sales Practices Investigation Report](https://www.sec.gov/Archives/edgar/data/72971/000119312517118654/d375947ddefa14a.htm).

- Taylor, F.W. (1911). [The Principles of Scientific Management](https://www.gutenberg.org/cache/epub/6435/pg6435-images.html).

- Edmondson, A. (1999). [Psychological Safety and Learning Behavior in Work Teams](https://doi.org/10.2307/2666999). Administrative Science Quarterly, 44(2), pp. 350–383.

- Strathern, M. (1997). Improving Ratings: Audit in the British University System. European Review, 5(3), pp. 305–321.

- Sweller, J. (1988). [Cognitive Load During Problem Solving: Effects on Learning](https://doi.org/10.1207/s15516709cog1202_4). Cognitive Science, 12(2), pp. 257–285.

The full academic discussion and reference list are included in the submitted project report.

---


**AVENORA BANK | FINANCE WITH FORESIGHT**

*Academic Project · Fictional Institution · Synthetic Evidence · December 2026*
