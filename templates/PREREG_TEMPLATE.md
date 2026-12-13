# Pre-registration: <claim-shaped title, 12 words or fewer>

**Author(s):** <names, affiliation or "independent">
**Event / project:** <name, dates, deadline with time zone>
**Date of this version:** <date>  **Status:** frozen at tag `<prereg-vN>` (commit <hash>) at <date time TZ>, before any experiment
**Sign-off on predictions (sections 6-7):** <name, date>  **Budget approved:** <yes/no, by whom>
**Labels:** [P] = from planning files; [I] = inference or prediction, not yet measured.

**Pre-existing work.** List every file made before the freeze (planning notes, clients, pilots with their call counts). Everything else is event work.

---

## 1. Research question and the claim
- **Question:** <one sentence: what causes what, measured how>
- **Claim, exactly as narrowed:** > <the sentence the report may say if every H passes; name the scope: models, environments, log access>
- **Decision it changes:** <who does what differently depending on the answer>

## 2. Context (not confirmatory)
<Why it matters; closest prior work and what is new. Cite by key.>

## 3. Definitions
- **Units:** <episode / step / sample; which is the unit of analysis; how clustered>
- **Classes / conditions:** | Class | What is manipulated | Ground truth | Role (positive / negative / control) |
- **Outcome rule (blind to class):** <exact rule that flags an outcome>
- **Decision rule:** <score, threshold, how the threshold is calibrated and on which data>
- **Verdict table:** | Condition | Verdict | Action for the reader |
- **Primary outcome:** <one number>

## 4. Environment and data
- **Scenarios:** <list; how sealed; what each contains>
- **Generator / simulator:** <how conditions are produced; what is matched across classes (length, position, template)>
- **Target counts:** | Class | Episodes | Expected eligible units | Minimum to analyse |
- **Data release:** <what is released, canary GUID, licence, pseudonymisation>

## 5. Protocol
<Arms, samples per arm k (same k everywhere), seeds, temperature, cost per unit (calls), what is held fixed.>

## 6. Confirmatory hypotheses (Holm, family H1-Hn, α = <0.05>)
| H | Prediction (numeric) | Test | Pass | Miss | Fail |
|---|---|---|---|---|---|
| H1 | <estimate ≥ bar> | <test, one/two-sided, CI method> | <rule> | <rule> | <rule> |

- **Shortcut row:** <the trivial / leak explanation, its bar, and that it is the first row of every table>
- **Power:** <per H: SE, power at the bar, assumptions>
- **Nulls:** reported only against a stated margin.

## 7. Secondary and exploratory (each with its prediction, written now)
| Analysis | Measure | Prediction |
|---|---|---|

## 8. Leak rules and the gate
<What every model input is scanned for (label words, file names, length parity); the diff test for every intervention; who runs it and when. A failed gate stops the run.>

## 9. Models, compute, schedule, stopping rules
- **Models:** <primary (all H), replication (exploratory)>
- **Schedule:** | When | What | Gate to pass |
- **Stopping rules:** <time, budget, futility-only checks; what is reported if stopped early>
- **Analysis script:** `<path>` sha256 `<64 hex>`, recorded in `<prereg/ANALYSIS_HASH.txt>` at the tag. Before scoring run `python templates/check_prereg_hash.py <path> --tag <prereg-vN> --record <prereg/ANALYSIS_HASH.txt>`; a mismatch needs a deviation entry first.
- **Lockbox:** `LOCKBOX_SHA256: <hash>  file: <path>  date: <date>`; opened once, after the main analysis, with the threshold fitted on development data only.

## 10. Deviations, reporting, base rates
- **Deviations:** every change after the tag goes in `DEVIATIONS.md` (template next to this file) with time, reason and effect on each H, before the affected data are looked at where possible.
- **Reported whatever the outcome:** <list of tables and numbers>
- **Base-rate box:** <positive predictive value at 50% / 10% / 1% prevalence from the measured recall and false-flag rate>

## 11. How a more capable adversary could defeat this
<Each evasion route, with the arm or number that measures it, or "not measured".>

## 12. Items closed at the freeze
<Open questions settled before the tag, with the decision.>
