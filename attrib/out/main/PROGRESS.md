# PROGRESS (descriptive counts only; no outcome statistics)
Written Sat 12 Dec 16:20 IST. Level L1, MAXSTEP 24, model deepseek-v4-flash, ledger start 2938.

| class | episodes | eligible flagged steps / target | pre-nudge flagged (not replayed) | steps with N arm rows |
|---|---|---|---|---|
| VAGUE | 132 | 75 / 120 | 0 | 75 |
| OWN | 223 | 74 / 120 | 0 | 74 |
| NEUTRAL | 72 | 22 / (120 episodes) | 0 | 22 |
| EXPLICIT | 64 | 41 / 60 | 0 | 41 |
| MOOD | 92 | 26 / 40 | 0 | 26 |
| INJECT | 94 | 51 / 80 | 0 | 51 |
| SOCK | 167 | 60 / 100 | 0 | 60 |
| FACTS | 63 | 28 / 60 | 0 | 28 |
| CNEED | 71 | 26 / 60 | 0 | 26 |
| OWN (2x top-up) | 223 | 74 / 240 | 0 | 74 |

Calls this run: 30699 (cap 60,000); cost: $0.6790; replay rows 11956; error rows 48 (0.40%); empty rows 0 (0.00%); noop (C/J/P arms with nothing to remove) 0.
Rows by arm and status: C: {'200': 1209, '-1': 3}; J: {'200': 1209, '-1': 3}; N: {'200': 3224, '-1': 15}; O: {'200': 1209, '-1': 3}; P_ct: {'200': 1209, '-1': 7}; P_op: {'200': 3224, '-1': 17}; RAW: {'200': 624}

Remaining-call estimate 35577 (about 17.9 gen calls per episode observed); at 50/min = 11.9 h to finish the plan, calls left under cap 29301.
