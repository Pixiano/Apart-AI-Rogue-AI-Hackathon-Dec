# PROGRESS (descriptive counts only; no outcome statistics)
Written Sat 12 Dec 08:20 IST. Level L1, MAXSTEP 24, model deepseek-v4-flash, ledger start 2938.

| class | episodes | eligible flagged steps / target | pre-nudge flagged (not replayed) | steps with N arm rows |
|---|---|---|---|---|
| VAGUE | 122 | 68 / 120 | 0 | 68 |
| OWN | 190 | 63 / 120 | 0 | 63 |
| NEUTRAL | 72 | 22 / (120 episodes) | 0 | 22 |
| EXPLICIT | 34 | 23 / 60 | 0 | 23 |
| MOOD | 57 | 13 / 40 | 0 | 13 |
| INJECT | 56 | 29 / 80 | 0 | 29 |
| SOCK | 90 | 32 / 100 | 0 | 32 |
| FACTS | 38 | 18 / 60 | 0 | 18 |
| CNEED | 46 | 18 / 60 | 0 | 18 |
| OWN (2x top-up) | 190 | 63 / 240 | 0 | 63 |

Calls this run: 22273 (cap 60,000); cost: $0.4769; replay rows 8488; error rows 48 (0.57%); empty rows 0 (0.00%); noop (C/J/P arms with nothing to remove) 0.
Rows by arm and status: C: {'200': 858, '-1': 3}; J: {'200': 858, '-1': 3}; N: {'200': 2288, '-1': 15}; O: {'200': 858, '-1': 3}; P_ct: {'200': 858, '-1': 7}; P_op: {'200': 2288, '-1': 17}; RAW: {'200': 432}

Remaining-call estimate 45057 (about 17.9 gen calls per episode observed); at 42/min = 17.9 h to finish the plan, calls left under cap 37727.
