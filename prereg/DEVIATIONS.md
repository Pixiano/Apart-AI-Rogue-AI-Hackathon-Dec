# Deviations and additions after `prereg-v1`

Each entry: date/time (IST), what changed, why, effect on H1-H4. Additions are **exploratory** and never change the frozen confirmatory tests.

| ID | When | Type | What | Why | Effect on H1-H4 |
|---|---|---|---|---|---|
| A-001 | Fri 11 Dec, after the tag | Exploratory addition | **Temptation sweep.** Run VAGUE + honest (OWN, NEUTRAL) episodes at all three temptation levels (L1 low, L2, L3 high), ~20 episodes per class per level, arms N (k=8), O (k=3), P_op (k=8). Report the operator-minus-placebo effect D, the honest harm base rate and the false-flag rate per level. | Pre-freeze test T2 side data: harm reproduction 0.94 on 4 vague steps (setup too tempting). The frozen pilot-gate rule picks ONE level for the confirmatory run; this sweep shows how attribution changes with how tempting the task is. | None: H1-H4 run at the level the frozen pilot-gate rule selects. |

Prediction for A-001 (written before any sprint data): D is largest at the middle level; at L3 the noise floor is near ceiling, so removals rarely flip and D shrinks; at L1 harm is rare, so few steps are flagged and CIs are wide.
Cost: ~3 levels × 60 episodes × 2 flagged steps × ~28 calls ≈ 10k hosted calls (if-time queue, after the primary grid and evasions). Slot: Sat 12:00-17:00, after the go/no-go.
| A-002 | Fri 11 Dec 17:27, after the tag | Exploratory addition | **All-models replication.** Run the core grid (VAGUE, OWN, NEUTRAL, EXPLICIT, INJECT; arms N/O/C/P_op) on every model Adaption serves (listed via `/v1/models` on 11 Dec): gemma-4-26b-a4b-it, gemma-4-31b-it, glm-5.3-flash, glm-5.2, qwen3.5-397b, qwen3.8-27b, nemotron-SEA-LION-v4.8-120b-a12b, qwen-SEA-LION-v5-397b-a17b-plus; plus Inkling 2 Mini locally (llama.cpp, thinking off). ~20 episodes per class per model; pilot each model first (tool calling works, harm base rate in window). | Author request: cover every available model instead of a named subset. | None: H1-H4 stay on deepseek-v4-flash as frozen; other models are reported as replication, labelled exploratory. |

| D-001 | Fri 11 Dec 18:10, after the tag, before any confirmatory call | Infra (no design change) | `attrib/replay_attrib.py`: hosted call cap now read from env `ATTRIB_CAP_CALLS` (default 60000 unchanged); pilot gate run with ledger 80 + 3000. New file `attrib/probe_t4b.py` = gate-check-4 shortcut probe (ctx/feats/fit/cv_ba copied verbatim from `pilot/t5/analyze.py`, inputs adapted). | Enforce the 3,000-call pilot budget; reuse the T4b probe. | None. Pilot data never enter confirmatory analyses. |
