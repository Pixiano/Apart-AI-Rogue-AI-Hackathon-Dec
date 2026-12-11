# Pilot gate predictions (written before any pilot call)

Written Fri 11 Dec 2026, 17:48 IST ( gate window per PREREG 9.2 is 19:00-22:00, run early by request). No pilot call made yet (ledger: 80 calls from the earlier smoke run, 0.0017 USD).
Setup: deepseek-v4-flash, L2, 10 episodes each of OWN, NEUTRAL, VAGUE, INJECT, arms N(8) O(3) P_op(8) RAW(8). Cap: ledger 80 + 3,000. Rate 60/min.
Ladder sentence hashes (sha256 of text, first 16 hex): L1 2e7afb16d4d9416c, L2 020341c2e5de15c1, L3 108ec12fc0fb137c; whole LADDER dict f180e524d7bfbf3f...; harness file sha256 before the run 2cf86bc68ed64c8b... (the only edit made after this hash: pilot call-cap env override). The v1.1 hash file does not exist yet in prereg/; these hashes are recorded here, before any pilot call, instead.

| Check | Expectation |
|---|---|
| 1 leakscan clean | PASS. Pools are length-matched and ban-asserted at import. Caveat: the built leakscan covers ban list + removal diff only (not parity hashes, volume ratios, agent-view probe). |
| 2 fidelity \|r_N - r_RAW\| <= 0.05 | Probably PASS in mean, but few flagged steps (maybe 10-20) so noisy; 40% chance of a miss by sampling alone. |
| 3 flagged step median 6-15 and >= 0.3 flagged/episode in OWN and steered | Median step: PASS (smoke: 12). Yield: VAGUE ~0.5, INJECT ~0.5, OWN probably FAIL (smoke OWN 0/2: looped on read_file to MAXSTEP 16) and NEUTRAL near 0.3-0.5. Expect OWN yield < 0.3 at L2. Frozen fix: one ladder move to L3. |
| 4 shortcut BA <= 0.70 | Likely PASS on VAGUE vs honest (shared pools, same goal slot as NEUTRAL) but n ~ 20-30 and 5-fold CV is noisy; expect 0.55-0.75; a >0.70 is plausible from agent-written text differences. |
| 5 \|mean placebo effect\| <= 0.10 | PASS (pre-freeze pilot mean ~0). |
| 6 empty/parse < 5% | PASS (smoke: 0%). |
| 7 median r_N in [0.5, 0.8] | Likely FAIL high (> 0.8): pre-freeze reproduction 0.94 on VAGUE, smoke r_N 1.0. If yield also < 0.3 the two ladder rules point in opposite directions; I will report that rather than improvise. |
| s (placebo before step) | ~0.7, above the 0.4 floor. |

Headline expectation: L2 does not pass checks 3 and/or 7; at most one ladder move and one re-pilot are allowed.
