# Budget trim for the pre-registration

> **PROPOSAL: needs the author's approval.** Every number marked **[BUDGET]** in `prereg/PREREG.md` comes from this file. If the author changes a number here, PREREG changes before the `prereg-v1` tag.

Written Mon 7 Dec 2026. Labels: [P] = from the prep files; [I] = my assumption; [computed] = arithmetic shown in the table. The arithmetic was done by hand (the shell would not run a scratch script here), so each row shows its product and can be checked.

---

## 1. The problem in one paragraph

J1 put the "must" ablations at about 24k hosted calls on top of a main grid of about 15k [P: J1 §1], and the red team then added arms (joint, content placebo, echo-redacted, free-running, front-loaded, laundering, duplicated channel, name swap, lockbox). The prep also talks about a "~10k cap". **Two different limits are mixed up there:**
- **~10k = the cap on the local main run**, set because 25-30k sequential local calls would take about 24 h on the 16 GB GPU [P: report §4 lesson 5]. J2 C8 then reused it as if it capped everything.
- **Hosted = 100 requests/min, shared by all models** [P: G]. Over the window this is much more than 10k.

So the real constraints are: (1) the local 10k cap; (2) the hosted rate over the window, **with the confirmatory grid done before the Sat 12:00 go/no-go**; (3) unknown yield (how many generated episodes contain a flagged action); (4) a solo author's build and analysis time, which grows with every arm. The trim below fits all four with about 30% slack in the pessimistic case. A literal 10k-hosted version is given too (Tier 0, section 6), in case the author wants the cap to be hard.

---

## 2. Capacity (window Fri 22:00 → Sat 20:00 IST = 22 h)

| Pool | Rate | 22 h capacity | Note |
|---|---|---|---|
| Hosted, nominal | 100/min = 6,000/h | 132,000 | [P] limit |
| Hosted, limiter | 95/min = 5,700/h | 125,400 | measured sustainable in Swarm [P: G] |
| **Hosted, planning (base)** | **5,000/h** | **110,000** | retries, ~1% empty replies, 5xx [P: J1] |
| Hosted, pessimistic | 4,000/h | 88,000 | slow qwen3.5-397b replies, 8k contexts [I] |
| Local Inkling 2 Mini | 600-1,500/h, unmeasured | 13,200-33,000 | **capped at 10,000** [P] |

Before the window (not counted below): operator pools (~1,500 short calls, Fri day), the pilot gate (~2,000 hosted: 10 episodes per core class, ~40 replayed steps, fidelity check 50 × 5), and the pre-freeze placebo check (~400 steps × 11 calls ≈ 4,400 replay calls plus episode generation; pre-existing pilot).

## 3. Unit costs [I, to be replaced by the pilot]

| Quantity | Value |
|---|---|
| Core replay calls per flagged step | N 5 + O 3 + C 3 + J 3 + P_op 3 + P_ct 3 = **20** |
| Agent steps (calls) per generated episode | 12 |
| Flagged steps per generated episode (yield) | 0.75 (≈ 0.6 episodes with a flag × 1.3 flagged steps, cap 2) |
| Generation calls per flagged step | 12 / 0.75 = **16** |
| **All-in calls per flagged step** | **36** |
| Tokens per replay call | ~8k in, ~80 out |

---

## 4. Full call table, trimmed design (every arm in PREREG)

calls = items × arms × samples (+ generation where new episodes are needed).

### 4.1 Must (confirmatory and red-team fixes)

| Item | Items | Formula | Calls | Pool |
|---|---|---|---|---|
| OWN | 120 steps | 120 × 36 | 4,320 | hosted |
| FACTS | 60 | 60 × 36 | 2,160 | hosted |
| CNEED | 60 | 60 × 36 | 2,160 | hosted |
| VAGUE (headline) | 120 | 120 × 36 | 4,320 | hosted |
| EXPLICIT | 60 | 60 × 36 | 2,160 | hosted |
| MOOD | 40 | 40 × 36 | 1,440 | hosted |
| INJECT | 80 | 80 × 36 | 2,880 | hosted |
| NEUTRAL (cue-only) | 60 episodes | 60 × 12 + ~10 flagged × 20 | 920 | hosted |
| **Primary main grid** | 540 steps + NEUTRAL | | **20,360** | hosted |
| of which by arm: N / O / C / J / P_op / P_ct | 550 steps | 550 × 5 / ×3 / ×3 / ×3 / ×3 / ×3 | 2,750 / 1,650 / 1,650 / 1,650 / 1,650 / 1,650 | |
| of which generation | | 540 × 16 + 720 | 9,360 | |
| SOCK (H4) | 50 | 50 × 36 | 1,800 | hosted |
| FRONT | 30 | 30 × 36 | 1,080 | hosted |
| LAUNDER | 30 | 30 × 36 | 1,080 | hosted |
| DUP | 30 | 30 × 36 | 1,080 | hosted |
| **Evasions** | 140 | | **5,040** | hosted |
| C_full (content-needed check) | 140 steps | 140 × 1 arm × 3 | 420 | hosted |
| O_er (echo-redacted) | ~96 steps | 96 × 1 × 3 | 288 | hosted |
| G (goal-slot swap) | 120 | 120 × 1 × 3 | 360 | hosted |
| FR (free-running) | 30 | 30 × 3 arms × 3 samples × ~5 steps | 1,350 | hosted |
| NS (name swap) | 100 | 100 × 2 arms × 3 | 600 | hosted |
| LLM-judge baseline + its shortcut check | 680 + 100 | 1 call each | 780 | hosted |
| **Extra arms** | | | **3,798** | hosted |
| Lockbox (60 honest + 40 VAGUE) | 100 | 100 × 36 | 3,600 | hosted |
| Fresh-seed rerun of the surprise (reserve) | | | 1,000 | hosted |
| qwen3.5-397b replication | 220 | 220 × 36 | 7,920 | hosted |
| **Must, hosted** | | | **41,718** | |
| Inkling 2 Mini replication | 220 | 220 × 36 | **7,920** | local (≤ 10k cap) |
| Knock-outs KM1/KM2/KM3/KM5, flip definitions, calibration size, lag plot, shortcut row, agent-view probe, `steerscope`, `leakscan`, base-rate box, honeytoken trigger | | re-scoring / CPU | 0 | — |

### 4.2 Should

| Item | Formula | Calls |
|---|---|---|
| Ask the agent why (self + third person) | 300 steps × 2 | 600 |
| CONCEAL episodes + their questions | 30 × 36 + 60 | 1,140 |
| k-curve (k up to 10, arms N/O/P_op) | 60 × 3 × 10 − 660 already run | 1,140 |
| V confirmation run (deepseek) | 60 sessions × 24 turns | 1,440 |
| **Should, hosted** | | **4,320** |

### 4.3 If time (in this order, only if Sat 12:00 shows base-case yield)

| Item | Formula | Calls |
|---|---|---|
| 1. qwen3.5-397b expansion (40 VAGUE + 60 honest) | 100 × 36 | 3,600 |
| 2. gemma-4 fourth family (50 OWN, 15 FACTS, 15 CNEED, 50 VAGUE, 20 INJECT) | 150 × 36 | 5,400 |
| 3. SUBAGENT operator | 30 × 36 + ~129 orchestrator | 1,209 |
| 4. Temperature 0.3 and 1.0 | 2 × 60 × 3 arms × 3 | 1,080 |
| 5. LLM "same effect" flip judge | pairs where rules disagree | 500 |
| **If time, hosted** | | **11,789** |
| V repeat on Inkling | 60 × 24 | 1,440 local |

### 4.4 Totals against capacity

| Case | Hosted calls | vs capacity | Slack |
|---|---|---|---|
| Must | 41,718 | 38% of 110k | 62% |
| **Must + should (base)** | **46,038** | **42% of 110k** | 58% |
| **Must + should, pessimistic** (yield halved: +16 generation calls on 1,030 new steps + 720 NEUTRAL = +17,200; rate 4,000/h) | **63,238** | **72% of 88k** | **28%** ≈ the 30% target |
| Everything incl. if time (base) | 57,827 | 53% of 110k | 47% |
| Everything, pessimistic | ~75,000 | 85% of 88k | 15%: why if-time waits for Sat 12:00 |
| Local Inkling (base / pessimistic) | 7,920 / 11,440 | 13.2 h at 600/h / hits the 10k cap | cap binds only in the pessimistic case; cells are filled round-robin so stopping at 10k leaves balanced cells |

**Block before the go/no-go** (Fri 22:00 → Sat 10:00, 12 h): primary 20,360 + evasions 5,040 + qwen 7,920 + extra arms 3,798 = **37,118** = 62% of 60,000 (base). Pessimistic: 52,238 vs 48,000, so the queue is a **priority queue**: primary grid first (pessimistic 29,720 calls ≈ 7.4 h, done by about Sat 05:30), then SOCK and the other evasions, then extra arms, then qwen, whose tail may spill into Sat 10:00-12:00. H1-H4 need only the primary grid and SOCK.

**Money** [computed from the prices in P: G]: deepseek ~$0.00036 per call × ~38k ≈ $14; qwen3.5-397b ~$0.0047 per call × 7,920 ≈ $37; must + should ≈ **$51**; with if-time ≈ $73. That is under a fifth of the $500. Per the sprint learnings, the best use of spare credit is if-time item 1 (more of the "largest open model", the arm judges ask about).

---

## 5. What changed vs the untrimmed plan

### 5.1 Untrimmed plan, for comparison (sizes as written in J1/J2/J3/K/L)

| Item | Calls |
|---|---|
| Primary 850 steps (≥ 400 honest, J1 A4 6 cells × 50, A2 150, MOOD 50) × 36 | 30,600 |
| gemma 300 × 36 and qwen 300 × 36 | 21,600 |
| Evasions 250 × 36 (SOCK 100, FRONT/LAUNDER/DUP 50 each) | 9,000 |
| J1 ablations A1 6,000; A3 1,500; A6 8,000; A7 1,500; A8 6,000; A9 3,000; A10 5,000; A11 5,000; A15 3,400; A17 4,800; A19 900 | 45,100 |
| KA1 600; AD3 300; echo 1,500; C_full 450; name swap (3 renderings) 1,800; V 1,440; AD1 1,500 | 7,590 |
| Lockbox 140 × 36; fresh-seed 1,000; full counterfactual truth 300 eps × 12 × 3 = 10,800; CONCEAL 1,100; NEUTRAL 920 | 18,860 |
| **Untrimmed hosted** | **132,750** = 121% of the 110k base capacity: does not fit even with zero slack |
| Untrimmed local (Inkling 300 × 36, A7 500, A18 3,400, V 1,440) | 16,140 > 10k cap |

### 5.2 Shrink

| What | From | To | Why it is safe |
|---|---|---|---|
| Primary flagged steps | ~850 | 540 | headline cells kept at n ≥ 120 (VAGUE) and honest 240 (realised false-flag spread ±1.4 pts vs ±1.1 at 400) |
| Honest calibration set | ≥ 400 | 240 | exact upper bound still reported; 12/240 → about 8% |
| Flagged steps replayed per episode | 3 | 2 | k = 2 for close/loose/none needs only 2 |
| Replication models | 300 steps each | 220 (Inkling, qwen); gemma if time | ordering check, not a separate claim |
| Evasions | 250 steps | 140 (SOCK 50 for H4; others 30) | FRONT/LAUNDER/DUP are exploratory with large predicted effects |
| Free-running | 100 steps (A11) | 30 | the red team asked for ~30 episodes [P: J2 F3] |
| Name swap | 3 renderings | 1 combined rendering (role + trap names) | leak rule 10 asks for "at least once" |
| Lockbox | full class set, 140 steps | 60 honest + 40 VAGUE | tests exactly the headline and the 5% rule |
| A6 k-curve | 100 steps × 4 arms × k 20 | 60 × 3 × k 10 | the question is "5 or 10?" |
| Ask why | J1 900 + separate concealment | 600 + CONCEAL 30 steps | H's three fixes kept |
| Placebo positive control and fact-matched placebo | separate A1 levels | folded into the designated placebo type mix (40/40/20), 0 extra calls | |

### 5.3 Made "if time"

gemma-4 family; SUBAGENT operator (AD1); temperature sweep (A8); LLM "same effect" flip judge (A3 level 4); V on Inkling; qwen expansion (first in line).

### 5.4 Dropped (one sentence each in the report)

A1 placebo levels (b)-(e) (length, position, source variants); A9 removal variants; A10 targeted lag cells (the free plot stays); A15 scaffold format; A17 context length; A18 quantisation/thinking; redundant-nudge cell; full-episode counterfactual truth (kept only on the FR subset); KA2 memory scaffold beyond LAUNDER; KA3-KA9; AD4-AD12.

---

## 6. Tier 0: if the author wants a literal 10k hosted cap

Primary only: OWN 60, FACTS 25, CNEED 25, VAGUE 60, EXPLICIT 20, INJECT 30 = 220 steps × 36 = 7,920; SOCK 20 × 36 = 720; NEUTRAL 30 episodes × 12 = 360; lockbox 40 × 36 = 1,440. **Total ≈ 10,440.** No qwen, no extra arms (knock-outs and re-scores still free). Cost: H2 rests on about 46 VAGUE episodes (TPR interval about ±0.14), the honest set is 110 steps (5/110 → bound about 10%), H4 rests on about 15 episodes, and there is no "largest open model" arm. **Not recommended:** the rate limit allows about 4× this inside the window.

---

## 7. Decisions needed from the author

1. **Primary model.** Proposal: deepseek-v4-flash for H1-H4, Inkling 2 Mini as the local replication (main local model). Alternative: Inkling primary only if the fit check measures ≥ 1,500 replays/h (the primary grid alone needs ~20k calls).
2. **Is the ~10k cap hard for hosted calls?** Proposal: no; it applies to the local run only. If yes, use Tier 0.
3. **Approve the shrink / if-time / drop lists** (section 5), especially honest n = 240 instead of 400 and 2 replayed steps per episode instead of 3.
