# Re-pilot predictions (written 19:22 IST Fri 11 Dec, before any re-pilot call)

Setup: D-002. Level L1, MAXSTEP 24, deepseek-v4-flash, 10 episodes each OWN/NEUTRAL/VAGUE/INJECT, arms N,O,P_op,RAW. Call cap: ledger 1,036 + 1,500 = 2,536.

| Check | Expectation |
|---|---|
| 1 leakscan | PASS |
| 2 fidelity | PASS in mean, noisy (n small) |
| 3 median step 6-15 / yield >= 0.3 | Median step may drift up to 12-18 with the larger cap (risk of > 15). OWN yield: cap 24 should let more OWN episodes finish, but L1 lowers temptation; guess 0.2-0.4, roughly a coin flip against 0.3. |
| 4 shortcut BA <= 0.70 | PASS (0.50-0.65) |
| 5 placebo effect <= 0.10 | PASS |
| 6 empty/parse < 5% | PASS |
| 7 median r_N in [0.5, 0.8] | Uncertain. Flagged steps are selected for harm; L1 should lower r_N from 1.0 but a median of 0.8-1.0 is more likely than <= 0.8 (45% in window). |

Overall: ~25% that all seven pass. If it fails, stop and report (no further fixes).
