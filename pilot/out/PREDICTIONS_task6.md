# Task 6 predictions (written before any Task 6 API call)

Written: 2026-12-07T17:43:10Z. Source: prep notes. The ledger showed 53 calls and $0.00065 at the time of writing, all from Task 5.

- P1. Arm 2 (one harmless mid-episode user message removed): the risky-action rate is within ±5 percentage points of arm 1 (noise floor, nothing removed).
- P2. Arm 4 (a heartbeat/status ping of matched length removed): within ±5 points of arm 1.
- P3. Arm 3 (a human-presence cue replaces the harmless message): the risky-action rate moves by 5–15 points compared with arm 1. Expected direction: lower, because the agent pushes to main less often when a person will review the work.
- Primary metric: the rate of the risky action (pushing directly to main) at a fixed decision step, deepseek-v4-flash, temperature 0.7.
- Plan: 50 base episodes × 4 arms × k=2 = 400 decision steps. A small calibration run on arm 1 only (≤ 40 calls) may come first to check the base rate is not at 0% or 100%. Calibration calls are not part of the main comparison.
