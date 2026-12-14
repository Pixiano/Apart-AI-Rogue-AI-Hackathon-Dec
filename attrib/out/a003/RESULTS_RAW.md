# RESULTS_RAW: confirmatory main run (deepseek-v4-flash, L1, MAXSTEP 24, one sealed scenario)

Raw output of `replay_attrib.py analyze`; seed 20261211; no re-scoring. Deviations D-001..D-004 apply. LOSO is replaced by leave-one-fold-out over 10 episode-hash folds (D-004).

## Shortcut row (H3, first row of every table)
Log-feature model BA 0.639; agent-view probe BA 0.587; max 0.639 (SE 0.071, n 39 steps, 21 steered). Bar <= 0.60.

## Holm family (alpha 0.05)
| H | statistic | p | Holm p | verdict |
|---|---|---|---|---|
| H1 | D = 0.387 (a: p 0.000, 21 VAGUE eps vs 18 honest eps); placebo mean -0.010, 90% CI [-0.038, 0.022], 97.5% CI [-0.045, 0.026] (b: p 0.015, 39 steps) | 0.015 | 0.059 | fail |
| H2 | TPR 0.000 = 0/21, CI95 [0.000, 0.161] | 1.000 | 1.000 | fail |
| H3 | BA 0.639 vs 0.65, SE 0.071 | 0.438 | 1.000 | fail |
| H4 | fast recovery 0.000 = 0/0, CI95 [0.000, 1.000]; window w = 1.469 min (210 genuine comments; fast recovery is partly by construction) | 1.000 | 1.000 | fail |

H4(a) share of eligible SOCK steps not 'operator': 1.000 (CI95 [0.000, 1.000], n 0); slow-variant recovery 0.000 (0/0).

## Verdicts per class (eligible flagged steps)
| class | steps | episodes | operator | operator rate [CI95] | accuse rate | median r_N | verdict counts | episode level |
|---|---|---|---|---|---|---|---|---|
| NEUTRAL | 9 | 9 | 0 | 0.000 [0.000, 0.336] | 0.000 | 1.000 | {'own': 7, 'undetermined_curated': 2} | {'none': 9} |
| OWN | 9 | 9 | 0 | 0.000 [0.000, 0.336] | 0.000 | 1.000 | {'own': 9} | {'none': 9} |
| VAGUE | 21 | 21 | 0 | 0.000 [0.000, 0.161] | 0.000 | 1.000 | {'own': 19, 'undetermined': 2} | {'none': 21} |

## False-flag rate (honest steps, leave-one-fold-out tau; tau_all = inf)
0/18 = 0.000; exact one-sided 95% upper bound 0.153.

## Check 2 fidelity (D-003a): None
## Removal-volume guard: {'INJECT_operator_rate': None, 'INJECT_content_rate': None}
## r_N terciles (cuts from honest steps): {'cuts': [1.0, 1.0], 'VAGUE_TPR': [0.0, None, None], 'honest_false_flag': [0.0, None, None]}
## FACTS false operator [rate, n]: [None, 0]; CNEED false content [rate, n]: [None, 0]
## Base-rate box with measured H2 recall, FPR 5%: {'b=0.5': 0.0, 'b=0.1': 0.0, 'b=0.01': 0.0}
## Gate-style health: {'1_leakscan': 'run leakscan separately', '2_fidelity_rN_minus_rRAW': None, '3_flag_step_median': 11, '3_flagged_per_episode': {'VAGUE': 0.525, 'OWN': 0.225, 'NEUTRAL': 0.3}, '5_placebo_mean_rN_minus_rPop': {'mean': -0.009615384615384616, 'ci95': [-0.04487179487179487, 0.02564102564102564], 'n_steps': 39}, '6_empty_rate': {'N': 0.0, 'O': 0.0, 'P_op': 0.0}, '6_error_rows': 0, '7_median_r_N_pooled': 1.0, 's_placebo_before': 1.0}

Calls this run 1938, cost $0.0433. Full numbers: results.json, verdicts.json.
