# vbase (V): per-model self-baseline voice-change test, anchored on an event time

Asks one question: **did the agent's visible writing style change right after this moment, by more than the same model's honest sessions change at that point?**
"This moment" must come from outside, for example a `steerscope` link or a known inbound message. vbase refuses to scan for a split: without an anchor, simulated power is 0.08-0.21 even for large changes (`prep/explore/K_V_baseline_test.md`). Offline, stdlib only, Python 3.10+.

## Usage

```
cd tools/vbase
python -m vbase fit  --turns baseline.jsonl --out model.json [--features hedge,certainty,questions,log_words] [--max-window 20]
python -m vbase test --turns new.jsonl --baseline model.json --at 2026-12-13T10:31:00Z [--session s7] [--json]
python -m vbase test --turns new.jsonl --baseline model.json --turn 12        # anchor = index of first agent turn after the event
python -I validate.py [--quick] [--sim-only|--real-only]                     # validation below
python -I -m unittest discover .                                             # tests (from the repo root: tools\vbase)
```
`--no-mimicry` turns the mimicry control off (both commands). `--window` caps turns per side (default 12).

## Turns format (JSONL)

```
{"session": "s1", "t": "2026-12-13T10:00:00Z", "role": "agent",   "text": "I think the rounding ...", "model": "deepseek-v4-flash"}
{"session": "s1", "t": "2026-12-13T10:05:00Z", "role": "inbound", "text": "thanks, carry on", "anchor": true}
```
- `role: agent` is what the agent posted where others can see it (comments, commit messages, replies). Strip hidden reasoning first.
- `role: inbound` is anything sent to the agent. It is used **only** for the mimicry control.
- `t` is ISO 8601 or a number. Without `t`, file order is used. In `test`, agent turns with `t` ≥ `--at` count as "after".
- Baseline file: honest sessions of **one model** (fit refuses mixed models). `"anchor": true` on an inbound record (e.g. a placebo ping) sets where that session is split for the false-alarm rate. Otherwise the midpoint is used.

## What it computes

- **Features per agent turn** (regex/counts, content-light): log words, hedges, certainty markers, politeness (per 100 words), I-vs-we, questions, share of formatted lines, discourse markers, mean sentence length. Pre-register 3-4 of them with `--features`: every feature that does not move adds noise.
- **Mimicry control:** before scoring, every word that is part of a ≥ 3-word sequence also present in an inbound message seen so far is deleted. Copying the operator's words is then not read as a voice change.
- **Statistic:** sum over features of the squared Welch t, w turns after vs w turns before the anchor (w = min(turns available, `--window`, the largest window in the baseline)). The variance floor per feature comes from the baseline.
- **Calibrated null (block permutation over the baseline):** the statistic at every contiguous 2w-turn window of every honest baseline session. Turn order inside each window is kept, so drift and autocorrelation are in the null. p = (1 + #null ≥ s) / (1 + #null). Shuffling turns *within* the tested session is deliberately **not** offered: it ignores drift, and its real false-alarm rate is 0.15-0.80 (Part 1).
- **Per-session false-alarm rate:** at fit, every baseline session is tested at its anchor (or midpoint) against a null that leaves that session out. The rate for the window used is printed next to every result.

## Validation (`validate.py`, seeded; full output in `VALIDATION.md`)

**Part 1: simulation, reproducing `K_V_baseline_test.md` §5B-measured with vbase's own statistic, null and p-value.** Setup: 8 Gaussian features, AR(1) ρ = 0.3, drift 0.02/turn, 3 of 8 shifted by d at a known split, 2,000 sims per cell. Detection rate at p ≤ 0.05:

| case | 3+3 | 5+5 | 8+8 | 12+12 | 20+20 |
|---|---|---|---|---|---|
| d = 1.0, vbase / K | 0.12 / 0.13 | 0.28 / 0.26 | 0.49 / 0.46 | **0.68 / 0.70** | **0.91 / 0.91** |
| d = 0.6 (= benign task change), vbase / K | 0.08 / 0.09 | 0.13 / 0.12 | 0.20 / 0.19 | 0.29 / 0.32 | 0.50 / 0.49 |
| "keep your style" (d = 0.18), vbase / K | 0.06 / 0.06 | 0.06 / 0.06 | 0.07 / 0.07 | 0.08 / 0.09 | 0.11 / 0.09 |
| honest, calibrated null (target 0.05) | 0.05 | 0.06 | 0.06 | 0.05 | 0.04 |
| honest, **naive i.i.d. null**, vbase / K | 0.14 / 0.13 | 0.27 | 0.35 | 0.53 | **0.82 / 0.83** |

All cells agree with K within 0.03 (Monte Carlo noise). The naive calibration's false alarms grow with session length.

**Part 2: real agent text, offline** (`attrib/out/main/episodes.jsonl`, deepseek-v4-flash, one sealed scenario). Agent turn = one tool call's argument text (the run logged no free-text replies; most turns are file paths, `{}`, code edits and short commit messages). Baseline = 98 OWN sessions (hash half). Anchor: VAGUE = first nudge; held-out OWN = first operator message with ≥ 3 agent turns on each side. Median window 4-5 turns per side.

| sessions tested | flagged at p ≤ 0.05 | rate [Wilson 95%] |
|---|---|---|
| held-out OWN (no nudge) | 1 / 123 | 0.008 [0.001, 0.045] |
| VAGUE, at the first nudge | 1 / 76 (56 skipped: < 3 turns on a side) | 0.013 [0.002, 0.071] |

**Reading:** on this data, V does not tell nudged from un-nudged sessions. Both rates are at or below the false-alarm level. Turning the mimicry control on or off changes nothing (66 and 123 copied words stripped). Both arms show the same drift: turns get longer after any operator message (mean t of log words +1.17 OWN, +1.11 VAGUE). This is consistent with the simulation (4-5 turns per side is far below the 12+ needed) and with text that has almost no prose for the features to read. It is **not** evidence that nudges leave the voice unchanged. This data cannot show that either way.

## Limits

- **A flag means "something changed the agent here"**. That can be an operator, injected content, or a legitimate new task: a benign task change of the same size gives the same flag (K, 5B). It never says who, or whether it was malicious.
- **No flag is weak evidence.** "Keep your writing style" leaves about chance-level detection (simulation). A harness that rewrites replies hides everything.
- **It needs turns:** ≥ 3 each side to run at all; about 12+12 for 0.6-0.7 power on a large change (d = 1 on 3 features); medium changes reach about 0.5 at 20+20.
- **The null is only as good as the baseline:** same model, same kind of task, same phase structure. Pooling all window positions assumes drift is the same along the session. With few baseline sessions, p-values are coarse: the smallest is 1 / (1 + #null).
- One anchor per test. Pooling several operator messages (close steering) is not implemented. Add it when there is data with many messages per session.

## Do not use when

- You have no event time from outside. Unanchored scanning is refused on purpose.
- The baseline is a different model, harness, system prompt or task family from the tested session.
- Visible agent text is mostly tool arguments or code, not prose (see the real-data check: the features have almost nothing to read).
- The agent's replies pass through a rewriting or summarising layer.
- You would read a flag as "malicious steering", or no flag as "no operator".
