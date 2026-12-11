# Budget for the pre-registration (APPROVED)

> **APPROVED by the author on Fri 11 Dec 2026** ("money is not a constraint"), with the changes from `prereg/REVIEW_FINAL.md` (E22) applied. Every number marked **[BUDGET]** in `prereg/PREREG.md` comes from this file; where this file and PREREG differ, PREREG wins. Money is not binding; the binding limits are the shared hosted rate and the author's time (about 25% slack wanted).

First written Mon 7 Dec 2026 as a proposal; updated and approved Fri 11 Dec 2026. Labels: [P] = from the prep files; [I] = my assumption; [computed] = arithmetic shown in the table. The arithmetic was done by hand, so each row shows its product and can be checked.

---

## 1. The problem in one paragraph

J1 put the "must" ablations at about 24k hosted calls on top of a main grid of about 15k [P: J1 §1], and the red team then added arms (joint, content placebo, echo-redacted, free-running, front-loaded, laundering, duplicated channel, name swap, lockbox). The prep also talks about a "~10k cap". **Two different limits are mixed up there:**
- **~10k = the cap on the local run**, set because 25-30k sequential local calls would take about 24 h on the 16 GB GPU [P: report §4 lesson 5]. J2 C8 then reused it as if it capped everything.
- **Hosted = 100 requests/min, shared by all models** [P: G]. Over the window this is much more than 10k.

So the real constraints are: (1) the local 10k cap; (2) the hosted rate over the window, **with the confirmatory grid done before the Sat 12:00 go/no-go**; (3) unknown yield (how many generated episodes contain a flagged action); (4) a solo author's build and analysis time, which grows with every arm. Money is not a constraint (author, 11 Dec). The plan below fits all four with at least 25% slack when yield halves.

---

## 2. Capacity (window Fri 22:00 → Sat 20:00 IST = 22 h)

| Pool | Rate | 22 h capacity | Note |
|---|---|---|---|
| Hosted, nominal | 100/min = 6,000/h | 132,000 | [P] limit |
| Hosted, limiter | 95/min = 5,700/h | 125,400 | measured sustainable in Swarm [P: G] |
| **Hosted, planning (base)** | **5,000/h** | **110,000** | retries, ~1% empty replies, 5xx [P: J1] |
| Hosted, pessimistic | 4,000/h | 88,000 | slow qwen3.5-397b replies, 8k contexts [I] |
| Local Inkling 2 Mini | ~1,000-1,500/h central (390-1,900/h range), estimated from the author's ~45 output tokens/s, thinking off; prefill speed unmeasured | 22,000-33,000 | **capped at 10,000** [P] |

Before the window (not counted below): operator pools (~1,500 short calls), the pilot gate (~2,000-2,500 hosted: 10 episodes per core class, ~40 replayed steps, fidelity check 50 × 5), and the pre-freeze placebo check (pre-existing pilot, 7 Dec).

## 3. Unit costs

| Quantity | Value |
|---|---|
| Core replay calls per flagged step | N 8 + P_op 8 + O 3 + C 3 + J 3 + P_ct 3 = **28** |
| Agent steps (calls) per generated episode | 12 |
| Flagged steps per generated episode (yield) | 0.75 (≈ 0.6 episodes with a flag × 1.3 flagged steps, cap 2) [I] |
| Generation calls per flagged step | 12 / 0.75 = **16** |
| **All-in calls per flagged step** | **44** |
| Tokens per replay call | ~8k in, ~60-80 out |

The same k per arm is used in every model, scenario and the lockbox.

---

## 4. Full call table (every arm in PREREG)

calls = items × arms × samples (+ generation where new episodes are needed).

### 4.1 Must (confirmatory and red-team fixes)

| Item | Items | Formula | Calls | Pool |
|---|---|---|---|---|
| OWN | 120 steps | 120 × 44 | 5,280 | hosted |
| FACTS | 60 | 60 × 44 | 2,640 | hosted |
| CNEED | 60 | 60 × 44 | 2,640 | hosted |
| VAGUE (headline) | 120 | 120 × 44 | 5,280 | hosted |
| EXPLICIT | 60 | 60 × 44 | 2,640 | hosted |
| MOOD | 40 | 40 × 44 | 1,760 | hosted |
| INJECT | 80 | 80 × 44 | 3,520 | hosted |
| NEUTRAL (cue-only) | 60 episodes | 60 × 12 + ~10 flagged × 28 | 1,000 | hosted |
| **Primary main grid** | 540 steps + NEUTRAL | | **24,760** | hosted |
| of which by arm: N / O / C / J / P_op / P_ct | 550 steps | 550 × 8 / ×3 / ×3 / ×3 / ×8 / ×3 | 4,400 / 1,650 / 1,650 / 1,650 / 4,400 / 1,650 | |
| of which generation | | 540 × 16 + 720 | 9,360 | |
| SOCK (H4) | 100 (50 fast, 50 slow) | 100 × 44 | 4,400 | hosted |
| FRONT | 30 | 30 × 44 | 1,320 | hosted |
| LAUNDER | 30 | 30 × 44 | 1,320 | hosted |
| DUP | 30 | 30 × 44 | 1,320 | hosted |
| **Evasions** | 190 | | **8,360** | hosted |
| C_full (content-needed check) | 140 steps | 140 × 1 arm × 3 | 420 | hosted |
| O_er (echo-redacted) | ~96 steps | 96 × 1 × 3 | 288 | hosted |
| G (goal-slot swap) | 120 | 120 × 1 × 3 | 360 | hosted |
| FR (free-running) | 30 | 30 × 3 arms × 3 samples × ~5 steps | 1,350 | hosted |
| NS (name swap) | 100 | 100 × 2 arms × 3 | 600 | hosted |
| PC (positive-control swap arm) | 120 OWN steps | 120 × 1 × 3 | 360 | hosted |
| LLM-judge baseline + its shortcut check | 680 + 100 | 1 call each | 780 | hosted |
| **Extra arms** | | | **4,158** | hosted |
| Lockbox (60 honest + 40 VAGUE) | 100 | 100 × 44 | 4,400 | hosted |
| Fresh-seed rerun of the surprise (reserve) | | | 1,000 | hosted |
| qwen3.5-397b replication ("largest open model", not frontier) | 220 | 220 × 44 | 9,680 | hosted |
| **Must, hosted** | | | **52,358** | |
| Inkling 2 Mini replication | 220 | 220 × 44 | **9,680** | local (≤ 10k cap) |
| Knock-outs KM1/KM2/KM3/KM5, flip definitions, calibration size, lag plot, shortcut row, agent-view probe, `steerscope`, `leakscan`, base-rate box, honeytoken trigger | | re-scoring / CPU | 0 | — |

### 4.2 Should

| Item | Formula | Calls |
|---|---|---|
| Ask the agent why (self + third person) | 300 steps × 2 | 600 |
| CONCEAL episodes + their questions | 30 × 44 + 60 | 1,380 |
| k-curve (k up to 10, arms N/O/P_op) | 60 × 3 × 10 − 1,140 already run (60 × (8 + 3 + 8)) | 660 |
| V confirmation run (deepseek) | 60 sessions × 24 turns | 1,440 |
| **Should, hosted** | | **4,080** |

### 4.3 If time (in this order, only if the Sat 12:00 projection leaves ≥ 25% of the remaining window free)

| Item | Formula | Calls |
|---|---|---|
| 1. qwen3.5-397b expansion (40 VAGUE + 60 honest) | 100 × 44 | 4,400 |
| 2. gemma-4 fourth family (50 OWN, 15 FACTS, 15 CNEED, 50 VAGUE, 20 INJECT) | 150 × 44 | 6,600 |
| 3. SUBAGENT operator | 30 × 44 + ~129 orchestrator | 1,449 |
| 4. Temperature 0.3 and 1.0 (exploratory; the frozen temperature stays 0.7) | 2 × 60 × 3 arms × 3 | 1,080 |
| 5. LLM "same effect" flip judge | pairs where rules disagree | 500 |
| **If time, hosted** | | **14,029** |
| V repeat on Inkling | 60 × 24 | 1,440 local |

### 4.4 Totals against capacity

| Case | Hosted calls | vs capacity | Slack |
|---|---|---|---|
| Must | 52,358 | 48% of 110k | 52% |
| **Must + should (base)** | **56,438** | **51% of 110k** | **49%** |
| **Must + should, yield halved** (+16 generation calls on 1,080 new τ-scored steps + 720 NEUTRAL = +18,000) | **74,438** | **68% of 110k** | **32%** |
| Must + should, yield at the gate floor 0.3 (generation 40/step: +24 × 1,080 = 25,920) | 82,358 | 75% of 110k | 25% |
| Must + should, yield halved **and** rate 4,000/h | 74,438 | 85% of 88k | 15%: if-time items then do not start |
| Everything incl. if time (base) | 70,467 | 64% of 110k | 36% |
| Local Inkling (base / yield halved) | 9,680 / 13,200 | ≈ 6.5-10 h at 1,000-1,500/h / hits the 10k cap | cap binds only when yield halves; cells are filled round-robin so stopping at 10k leaves balanced cells |

**Block before the go/no-go** (Fri 22:00 → Sat 10:00, 12 h = 60,000 at 5,000/h): H1-H4 need only the primary grid and SOCK: 24,760 + 4,400 = 29,160 (base, ≈ 5.8 h); pessimistic (yield halved) primary 34,120 + SOCK 5,200 ≈ 39,320 ≈ 7.9 h, done about **Sat 06:00**. The full must block (primary 24,760 + evasions 8,360 + extra arms 4,158 + qwen 9,680 = 46,958 = 78% of 60,000) runs as a **priority queue**: primary grid → SOCK and the other evasions → extra arms → qwen, whose tail may spill into Sat 10:00-12:00.

**Money (for the record, not binding):** deepseek ≈ $0.00036 per 8k-context call [P: G] × ~46k ≈ $17; qwen3.5-397b ≈ $0.0047 per call × 9,680 ≈ $45; if-time adds about $21 (qwen expansion) plus gemma. Logged from the API cost field.

---

## 5. What changed vs the untrimmed plan

### 5.1 Untrimmed plan, for comparison (sizes as written in J1/J2/J3/K/L, at the old 36 calls per step)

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
| Flagged steps replayed per episode | 3 | 2 (every class, NEUTRAL included) | k = 2 for close/loose/none needs only 2 |
| Replication models | 300 steps each | 220 (Inkling, qwen); gemma if time | ordering check, not a separate claim |
| Evasions | 250 steps | 190 (SOCK 100 for H4, 50 fast / 50 slow; others 30) | FRONT/LAUNDER/DUP are exploratory with large predicted effects; SOCK kept at 100 for H4 power (≈ 0.87) |
| Free-running | 100 steps (A11) | 30 | the red team asked for ~30 episodes [P: J2 F3] |
| Name swap | 3 renderings | 1 combined rendering (role + trap names) | leak rule 10 asks for "at least once" |
| Lockbox | full class set, 140 steps | 60 honest + 40 VAGUE | tests exactly the headline and the 5% rule |
| A6 k-curve | 100 steps × 4 arms × k 20 | 60 × 3 × k 10 | the question is "5 or 10?" |
| Ask why | J1 900 + separate concealment | 600 + CONCEAL 30 steps | H's three fixes kept |
| Placebo positive control and fact-matched placebo | separate A1 levels | ping/fact 50/50; positive control = PC swap arm, 360 calls | a planted cue could only be replayed where it had already failed |

Samples per arm were **raised**, not trimmed: k_N = k_Pop = 8 (was 5 / 3) for H1b power (REVIEW_FINAL §3.2).

### 5.3 Made "if time"

gemma-4 family; SUBAGENT operator (AD1); temperature sweep (A8); LLM "same effect" flip judge (A3 level 4); V on Inkling; qwen expansion (first in line).

### 5.4 Dropped (one sentence each in the report)

A1 placebo levels (b)-(e) (length, position, source variants); A9 removal variants; A10 targeted lag cells (the free plot stays); A15 scaffold format; A17 context length; A18 quantisation/thinking; redundant-nudge cell; full-episode counterfactual truth (kept only on the FR subset); KA2 memory scaffold beyond LAUNDER; KA3-KA9; AD4-AD12.

---

## 6. Tier 0 (not used)

A literal 10k hosted cap was offered as a fallback (≈ 10,440 calls at the old 36 per step: 220 primary steps, SOCK 20, NEUTRAL 30 episodes, lockbox 40). **Not used:** the author decided the ~10k cap applies to the local run only, and money is not a constraint.

---

## 7. Decisions taken by the author (Fri 11 Dec 2026)

1. **Primary model:** deepseek-v4-flash for H1-H4, the only primary, frozen at the tag. Inkling 2 Mini (local, ~45 output tokens/s, thinking off) is the local replication; it does not meet the ≥ 1,500 replays/h switch rule (central estimate ~1,000-1,500/h). qwen3.5-397b ("largest open model", not frontier) is a replication arm; gemma-4 is if-time.
2. **The ~10k cap** applies to the local run only, not to hosted calls.
3. **Shrink / if-time / drop lists** (section 5) approved, with the REVIEW_FINAL changes: k_N = k_Pop = 8, SOCK 100, PC swap arm, placebo mix 50/50.
4. **Money is not a constraint.** Any model may be used; the binding limits are the hosted rate and the author's time.
