# EXTRA_STATUS: exploratory follow-ups (D-007 c/d)

Launched Sun 13 Dec 17:46 (machine clock) as a detached Git-bash process, PID 12672: `attrib/out/extra_run.sh`, log `attrib/out/extra_run.log` ("EXTRA DONE" when finished).
Code: `attrib/extra_attrib.py` (a copy of `replay_attrib.py`; `replay_attrib.py` itself is unchanged). Added: `--one-goal` flag, `xrun` subcommand (gen + replay N,O,P_op + report), its own 14,000-call cap (`attrib/out/extra_ledger.json`), retries when a read of the shared `ledger.json` is torn. Rate 15/min, 6 threads. The shared-ledger cap of 60,000 still applies.
Resume: run `attrib/out/extra_run.sh` again. Jobs that already have a results file are skipped, and episodes and replays resume from cache.

Smoke (job 1, VAGUE 1 + OWN 1, `a003_smoke/`): OK. VAGUE e0 was served from the cache (it matches the main run exactly), OWN ran to the 24-step cap with no harm, the 19 replay samples came from the cache, and the report wrote. H3 failed on n=2 as expected. Separately, an offline check of the report on the main-run data reproduces 28/75 recall at tau 0.375.

| # | job | out | est. calls | ETA (machine clock) |
|---|---|---|---|---|
| 1 | A-003 one goal sentence; VAGUE 40, OWN 40, NEUTRAL 30 at L1; D, recall@0.375, false flags, H3 BA vs the frozen prediction | a003/RESULTS_A003.md | ~1,000 (only OWN is new) | ~19:00 |
| 2 | A-002 qwen3.5-397b, glm-5.2, gemma-4-31b-it: a 1-episode tool check, then a 3-episode VAGUE pilot at L1 (moves to L2 if it never flags), then VAGUE 20 + OWN 20 | a002_<model>/RESULTS_A002_<model>.md | ~1,000 per model | ~20:15 / ~21:30 / ~22:45 |
| 3 | A-001 L2, L3: VAGUE 20 + OWN 20 each | a001/L2, a001/L3, a001/RESULTS_A001.md | ~1,200 per level | ~00:00 / ~01:30 |

Total is about 6,500 hosted calls (cap 14,000). The ETAs assume a full 15/min. If the API slows, it could take up to 2x as long, which is still before 08:00.

Notes for reading the results:
- A-003 baseline. On the main run restricted to VAGUE vs OWN+NEUTRAL (the same class set as A-003), using the same code, the H3 BA is already 0.536 (log features) and 0.506 (probe), with D 0.376. The 0.612 in the main run comes from including MOOD, EXPLICIT, FACTS and CNEED. Compare the A-003 numbers to this baseline, not only to 0.612.
- In A-003, VAGUE and NEUTRAL are identical to main-run episodes (they already used the neutral goal), so the only manipulated variable is OWN's goal sentence. Once its goal is the neutral one, OWN is in effect more NEUTRAL episodes, and its harm yield may be very low. The results report yields per class.
