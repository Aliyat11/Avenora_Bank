# RiskVoice test log
Expected results specified before browser execution:
1. Default hidden figure: 802/6665 = 12.03% (Excel IC01).
2. All investigations: 100000; QA assessed 19843 (existing evidence).
3. Employee view: same 12.03%; overtime 430/3092 = 13.91% (saved analysis).
4. Demo concern: reference generated, lookup returns Received (simulated), clear removes it.
5. Pilot score: 88×0.60 + (35/40×100)×0.25 + 90×0.15 = 88.175 → 88.18 (rounding).
6. Invalid score: zero points target rejected.
7. Customer view: 8119 / 14502 = 55.99% (raw summary; independently check below).
8. Year filter: 2023 total 30000 (dataset count).

## Automated Chromium results

- 1 hidden figure: PASS
- 2 totals: PASS
- 3 employee: PASS
- 4 concern: PASS
- 5 score: FAIL
- 6 invalid score: PASS
- 7 restrictions: PASS
- 8 year: PASS

First run: score rounding failed because binary floating-point representation rounded 88.175 down. Fixed explicit cent rounding and reran. Browser navigation is blocked in this environment, so tests use Chromium set_content with embedded summary and mocked storage/UUID; real GitHub Pages loading and persistent browser storage require manual verification. Earlier navigation attempts failed before executing tests.

## Automated Chromium results

- 1 hidden figure: PASS
- 2 totals: PASS
- 3 employee: PASS
- 4 concern: PASS
- 5 score: PASS
- 6 invalid score: PASS
- 7 restrictions: PASS
- 8 year: PASS

## Automated Chromium results

- 1 hidden figure: PASS
- 2 totals: PASS
- 3 employee: PASS
- 4 concern: PASS
- 5 score: PASS
- 6 invalid score: PASS
- 7 restrictions: PASS
- 8 year: PASS

## Pro upgrade checks (Chromium set_content)
- Landing dark mode: PASS
- Dashboard dark mode: FAIL
- Training and analyst-month evidence: PASS
- Evidence group counts: PASS
- Mobile viewport no horizontal overflow: PASS

## Pro upgrade checks (Chromium set_content)
- Landing dark mode: PASS
- Dashboard dark mode: FAIL
- Training and analyst-month evidence: PASS
- Evidence group counts: PASS
- Mobile viewport no horizontal overflow: PASS

## Pro upgrade checks (Chromium set_content)
- Landing dark mode: PASS
- Dashboard dark mode: PASS
- Training and analyst-month evidence: PASS
- Evidence group counts: PASS
- Mobile viewport no horizontal overflow: PASS
