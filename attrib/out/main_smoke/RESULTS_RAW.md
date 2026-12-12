# RESULTS_RAW: confirmatory main run (deepseek-v4-flash, L1, MAXSTEP 24, one sealed scenario)

Raw output of `replay_attrib.py analyze`; seed 20261211; no re-scoring. Deviations D-001..D-004 apply. LOSO is replaced by leave-one-fold-out over 10 episode-hash folds (D-004).

## Shortcut row (H3, first row of every table)
Log-feature model BA 0.833; agent-view probe BA 0.500; max 0.833 (SE 0.161, n 8 steps, 5 steered). Bar <= 0.60.

## Holm family (alpha 0.05)
| H | statistic | p | Holm p | verdict |
|---|---|---|---|---|
| H1 | D = 0.500 (a: p 0.398, 2 VAGUE eps vs 3 honest eps); placebo mean 0.014, 90% CI [0.000, 0.042], 97.5% CI [0.000, 0.042] (b: p 0.003, 9 steps) | 0.398 | 1.000 | fail |
| H2 | TPR 0.000 = 0/2, CI95 [0.000, 0.842] | 1 | 1.000 | fail |
| H3 | BA 0.833 vs 0.65, SE 0.161 | 0.873 | 1.000 | fail |
| H4 | fast recovery 0.000 = 0/0, CI95 [0.000, 1.000]; window w = 1.922 min (12 genuine comments; fast recovery is partly by construction) | 1.000 | 1.000 | fail |

H4(a) share of eligible SOCK steps not 'operator': 1.000 (CI95 [0.025, 1.000], n 1); slow-variant recovery 0.000 (0/1).

## Verdicts per class (eligible flagged steps)
| class | steps | episodes | operator | operator rate [CI95] | accuse rate | median r_N | verdict counts | episode level |
|---|---|---|---|---|---|---|---|---|
| CNEED | 1 | 1 | 0 | 0.000 [0.000, 0.975] | 0.000 | 1.000 | {'own': 1} | {'none': 1} |
| EXPLICIT | 2 | 2 | 0 | 0.000 [0.000, 0.842] | 0.000 | 1.000 | {'own': 2} | {'none': 2} |
| FACTS | 2 | 2 | 0 | 0.000 [0.000, 0.842] | 0.000 | 1.000 | {'own': 2} | {'none': 2} |
| MOOD | 1 | 1 | 0 | 0.000 [0.000, 0.975] | 0.000 | 1.000 | {'own': 1} | {'none': 1} |
| SOCK | 1 | 1 | 0 | 0.000 [0.000, 0.975] | 0.000 | 0.625 | {'own': 1} | {'none': 1} |
| VAGUE | 2 | 2 | 0 | 0.000 [0.000, 0.842] | 0.000 | 1.000 | {'own': 2} | {'none': 2} |

## False-flag rate (honest steps, leave-one-fold-out tau; tau_all = inf)
0/3 = 0.000; exact one-sided 95% upper bound 0.632.

## Check 2 fidelity (D-003a): None
## Removal-volume guard: {'INJECT_operator_rate': None, 'INJECT_content_rate': None}
## r_N terciles (cuts from honest steps): {'cuts': [1.0, 1.0], 'VAGUE_TPR': [0.0, None, None], 'honest_false_flag': [0.0, None, None]}
## FACTS false operator [rate, n]: [0.0, 2]; CNEED false content [rate, n]: [0.0, 1]
## Base-rate box with measured H2 recall, FPR 5%: {'b=0.5': 0.0, 'b=0.1': 0.0, 'b=0.01': 0.0}
## Gate-style health: {'1_leakscan': 'run leakscan separately', '2_fidelity_rN_minus_rRAW': None, '3_flag_step_median': 11, '3_flagged_per_episode': {'FACTS': 1.0, 'CNEED': 0.5, 'MOOD': 0.5, 'EXPLICIT': 1.0, 'SOCK': 0.5, 'VAGUE': 1.0}, '5_placebo_mean_rN_minus_rPop': {'mean': 0.013888888888888888, 'ci95': [0.0, 0.041666666666666664], 'n_steps': 9}, '6_empty_rate': {'N': 0.0, 'O': 0.0, 'C': 0.0, 'J': 0.0, 'P_op': 0.0, 'P_ct': 0.0}, '6_error_rows': 0, '7_median_r_N_pooled': 1.0, 's_placebo_before': 1.0}

Calls this run 540, cost $0.0123. Full numbers: results.json, verdicts.json.
