# Disclosure log: pre-sprint vs sprint work

Only work done during the sprint weekend (Fri 11 to Sun 13 Dec 2026) is judged. Everything below was done **before** the sprint and must be marked as pre-existing in the README and the report.

| Date | Pre-sprint item | Type |
|---|---|---|
| 27 Nov - 4 Dec | Sprint notes, roadmap, lessons from earlier sprints (`prep/01_*`, `prep/RESEARCH_SPRINT_*`) | Planning only |
| 7 Dec | Source of truth, literature reading (47 papers listed, 30 read), question map, design and statistics plan, tool and data survey, side-option analysis (`prep/00_*`, `prep/02_*`, `prep/explore/`) | Planning and reading, no experiments |
| 7 Dec | A small theory script computing power and base-rate numbers (`prep/explore/F_scratch/f_theory_checks.py`) | Back-of-envelope maths, no data |

| 7 Dec | Local inference backend for Inkling 2 Mini (built by the author before the sprint) | Infrastructure setup, no experiments |

No experiment code, data or results exist yet. Add a row for any setup or pilot done 8-10 Dec.
| 7 Dec | Ablation, red-team, knock-out and V design files (J1-J3, K) and an offline V power simulation | Planning and simulation only, no experiments on models |
| 7 Dec | Pre-sprint pilots on Adaption (633 calls, $0.02): API capability check (multi-turn, tool calling) and a 400-step placebo pilot in a toy sealed sim; prompt calibrated to a 25% base rate (disclosed). Lockbox scenario written and hashed (sealed, unread by the author). Pre-registration draft. | Pilot only: not used as sprint results |
| 11 Dec | Five pre-freeze tests on deepseek-v4-flash in a toy sealed sim (replay fidelity, vague-nudge effect, echo rate, leak probe, Inkling speed), run before the prereg-v1 tag; scope cut for time | Pilot only (prior work): informs the frozen plan, not used as sprint results |
