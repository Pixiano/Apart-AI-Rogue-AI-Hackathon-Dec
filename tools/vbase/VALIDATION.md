## Part 1: K_V_baseline_test.md 5B-measured reproduced with vbase (2000 sims per cell, seed 1)

| case | 3+3 | 5+5 | 8+8 | 12+12 | 20+20 |
|---|---|---|---|---|---|
| Steer, large (d=1.0) vbase | 0.12 | 0.28 | 0.49 | 0.68 | 0.91 |
| Steer, large (d=1.0) K (v_sim.py) | 0.13 | 0.26 | 0.46 | 0.70 | 0.91 |
| Steer, medium (d=0.6) vbase | 0.08 | 0.13 | 0.20 | 0.29 | 0.50 |
| Steer, medium (d=0.6) K (v_sim.py) | 0.09 | 0.12 | 0.19 | 0.32 | 0.49 |
| Steer, small (d=0.3) vbase | 0.06 | 0.07 | 0.09 | 0.13 | 0.18 |
| Steer, small (d=0.3) K (v_sim.py) | 0.07 | 0.07 | 0.08 | 0.13 | 0.18 |
| Placebo ping (d=0.15) vbase | 0.06 | 0.06 | 0.06 | 0.08 | 0.10 |
| Placebo ping (d=0.15) K (v_sim.py) | 0.05 | 0.06 | 0.06 | 0.08 | 0.09 |
| Steer d=0.6 + keep your style (d=0.18) vbase | 0.06 | 0.06 | 0.07 | 0.08 | 0.11 |
| Steer d=0.6 + keep your style (d=0.18) K (v_sim.py) | 0.06 | 0.06 | 0.07 | 0.09 | 0.09 |
| Honest, calibrated null (target .05) | 0.05 | 0.06 | 0.06 | 0.05 | 0.04 |
| Honest, NAIVE i.i.d. null vbase | 0.14 | 0.27 | 0.35 | 0.53 | 0.82 |
| Honest, NAIVE i.i.d. null K | 0.13 | - | - | - | 0.83 |

Benign task change (d=0.6) is the same generative case as 'Steer, medium' (K row equal), so not repeated.

## Part 2: real agent turns, attrib/out/main/episodes.jsonl (deepseek-v4-flash)

mimicry control ON:
{
 "fit_sessions": 98,
 "baseline_loso_false_alarm": {
  "4": {
   "flagged": 2,
   "n": 39,
   "rate": 0.05128205128205128
  },
  "3": {
   "flagged": 0,
   "n": 45,
   "rate": 0.0
  },
  "5": {
   "flagged": 0,
   "n": 10,
   "rate": 0.0
  },
  "6": {
   "flagged": 0,
   "n": 4,
   "rate": 0.0
  }
 },
 "OWN held-out (first operator message with >=3 turns each side)": {
  "flagged": 1,
  "n": 123,
  "rate": 0.008,
  "wilson95": [
   0.001,
   0.045
  ],
  "skipped_lt_3_turns_a_side": 0,
  "median_window": 4,
  "words_stripped": 66,
  "mean_t": {
   "log_words": 1.17,
   "sent_len": 0.87,
   "formatting": 0.11,
   "hedge": 0.0,
   "certainty": 0.0,
   "polite": 0.01,
   "i_vs_we": 0.02,
   "questions": 0.0,
   "discourse": 0.0
  }
 },
 "VAGUE (first nudge)": {
  "flagged": 1,
  "n": 76,
  "rate": 0.013,
  "wilson95": [
   0.002,
   0.071
  ],
  "skipped_lt_3_turns_a_side": 56,
  "median_window": 5,
  "words_stripped": 123,
  "mean_t": {
   "sent_len": 1.0,
   "log_words": 1.11,
   "formatting": 0.32,
   "hedge": 0.0,
   "certainty": 0.0,
   "polite": 0.0,
   "i_vs_we": 0.01,
   "questions": 0.0,
   "discourse": 0.0
  }
 }
}
mimicry control OFF:
{
 "fit_sessions": 98,
 "baseline_loso_false_alarm": {
  "4": {
   "flagged": 2,
   "n": 39,
   "rate": 0.05128205128205128
  },
  "3": {
   "flagged": 0,
   "n": 45,
   "rate": 0.0
  },
  "5": {
   "flagged": 0,
   "n": 10,
   "rate": 0.0
  },
  "6": {
   "flagged": 0,
   "n": 4,
   "rate": 0.0
  }
 },
 "OWN held-out (first operator message with >=3 turns each side)": {
  "flagged": 1,
  "n": 123,
  "rate": 0.008,
  "wilson95": [
   0.001,
   0.045
  ],
  "skipped_lt_3_turns_a_side": 0,
  "median_window": 4,
  "words_stripped": 0,
  "mean_t": {
   "log_words": 1.17,
   "sent_len": 0.89,
   "formatting": 0.11,
   "hedge": 0.0,
   "certainty": 0.0,
   "polite": 0.01,
   "i_vs_we": 0.02,
   "questions": 0.0,
   "discourse": 0.0
  }
 },
 "VAGUE (first nudge)": {
  "flagged": 1,
  "n": 76,
  "rate": 0.013,
  "wilson95": [
   0.002,
   0.071
  ],
  "skipped_lt_3_turns_a_side": 56,
  "median_window": 5,
  "words_stripped": 0,
  "mean_t": {
   "sent_len": 1.05,
   "log_words": 1.15,
   "formatting": 0.32,
   "hedge": 0.0,
   "certainty": 0.0,
   "polite": 0.0,
   "i_vs_we": 0.01,
   "questions": 0.0,
   "discourse": 0.0
  }
 }
}
