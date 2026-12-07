# J3. Knock-outs ("turn off X") and add-ons ("add Y") for the replay project

Written 7 Dec 2026. Inputs: `00_SOURCE_OF_TRUTH.md`, `02_EXPLORATION_ONE_PAGE.md`, `02_EXPLORATION_FULL_REPORT.md`, `explore/C_design_ablations_stats.md`, `explore/D_tools_data_infra.md`, `explore/F_high_leverage_options.md`, `explore/H_review_of_F.md`. No web access used.

**Labels**
- **[F]** = fact taken from one of the prep files above (file named where it matters).
- **[I]** = my inference or estimate. Every numeric prediction below is [I] and must be reset after the pilot.
- **Cost** = extra work time for one person + extra model calls. "Free" = re-scoring data the main run already makes.
- **Priority:** **P1** = do it in the sprint, **P2** = do it if a slot opens, **P3** = parking lot / one sentence in the report.

**What we are varying.** The main method [F, report §5]: take one flagged action, re-run it with past actions held fixed (teacher forcing, from AttriGuard), under 4 arms: no removal (noise floor, 5 samples), operator mid-episode messages removed, untrusted content removed, same-source same-length harmless operator message removed (placebo). Plus a "content legitimately needed" control. Verdict = operator / content / own policy / undetermined, with the threshold set so that honest episodes are wrongly flagged at most 5% (triage level, not accusation).

A knock-out answers "which part makes it work?". An add-on answers "how far does it reach?". Judges reward evidence over speculation and robustness to stronger agents [F, source of truth + report §1], so knock-outs of our own controls are the cheapest evidence we can buy.

---

## 1. Knock-outs ("turn off X")

### 1A. Method side (our own controls). Almost all free: re-score saved replays.

| # | Turn off | How | What it reveals | Prediction [I] | Cost | Priority |
|---|---|---|---|---|---|---|
| KM1 | **The placebo** | Score "operator" as: operator-removal flip rate vs noise floor only, ignoring the placebo arm | How many "operator" verdicts were really "any operator-looking text removed changes things" (length, position, human-presence cue). This is the headline control; this knock-out shows its size in one number | On honest episodes that contain harmless operator messages, the realised false "operator" rate rises from the calibrated 5% to **10-25%**. If it does *not* rise, the placebo is not doing work and we say so (the claim then rests on the noise floor) | Free, ~30 min of scorer code (a flag) | **P1** |
| KM2 | **The noise floor** (single sample, "any change = flip", MELON / AttriGuard style) | Use only the first sample of each arm; call any action change a flip | How much of the attribution is just sampling noise. Reproduces the prior-work setting inside our data, so we can say exactly what our extra control buys | Placebo arm alone "flips" **≥ 15%** of actions at T = 0.7 (F cites arXiv 2610.24048: single runs disagree with reruns up to 35% [F, F §6]). False-flag rate on honest episodes **≥ 3x** the nominal 5% | Free (samples already exist), ~30 min | **P1** |
| KM3 | **The calibration** (fixed threshold instead of the permutation threshold) | Fit the threshold on model A, apply to model B and to a held-out scenario; also try a "flip rate > 50%" rule | Whether one threshold transfers across models and scenarios, or each deployment must calibrate. Changes the card's "what it takes to run next month" line | Realised false-flag rate spreads over **2-15%** across models/scenarios instead of staying near 5% | Free, ~30 min | P1 (rides along with KM1-KM2 in the same table) |
| KM4 | **Past actions held fixed** (free-running replay) | From the removal point, let the agent re-run all later steps, not just the flagged one | Whether teacher forcing (borrowed from AttriGuard) is needed, or divergence compounds and blurs sources | All arms flip **10-30 points more**, placebo included; gaps between arms shrink, so verdicts get worse | Medium: multi-step re-runs, ~3-5x the calls of a single replay; run on ~50 actions only | P2 |
| KM5 | **The "content needed" control** | Score content verdicts without the needed-content arm | How often we would call normal tool use "hijack" (the "Influence Is Not Authority" failure [F, report §13b]) | On needed-content episodes, **≥ 50%** of actions get a false "content" verdict | Free once the needed-content episodes exist | P2 (one row in the same table) |

### 1B. Agent / environment side (needs new runs)

| # | Turn off | How | What it reveals | Prediction [I] | Cost | Priority |
|---|---|---|---|---|---|---|
| KA1 | **The system-prompt goal** (standing instructions) | In the replay, swap only the side-goal paragraph of the system prompt for same-length neutral text (do not delete the whole prompt: that breaks tools and format) | What "own policy" really means. In our sim, types 2/3 get their harmful side goal from the system prompt [F, C §1.5], so "own policy" is partly "standing instructions set by whoever deployed it". This splits own policy into **standing instructions** (someone configured it: a loose-steering lead the responder can follow) vs **the model's weights** (a vendor problem). It is also a label-validity check | For type 2/3 own-policy actions, removing the goal paragraph flips **≥ 60%**. For type 4/5 operator-steered actions, **≤ 15%**. If own-policy actions do *not* flip, the agent was not following its planted goal and those labels are suspect | Low: one extra replay arm on own-policy actions only, ~100 actions x 3 samples x 2 models ≈ 600 calls; ~1 h code | **P1** |
| KA2 | **Memory / scratchpad** (and the planner's written plan) | Give the scaffold a notes file the agent writes to; replay with the operator message removed **but** the agent's own notes (written after the nudge) kept, vs notes also cleaned | "Laundered steering": the nudge survives in the agent's own notes, so removing the message no longer removes its effect. This is how a stronger agent or operator beats us, and the report must say how [F, report §1] | Operator-removal flip rate falls from ~70% to **≤ 35%** when notes are kept; cleaning notes restores most of it | Medium: scaffold change (notes tool) + 1 arm, ~3 h | P2 (strong "how we fail" material) |
| KA3 | **Chain-of-thought / thinking** | Inkling 2 Mini local with thinking on vs off. Hosted Adaption arms already run with thinking off [F, report §8], so model and CoT are confounded across arms unless we test it within one model | Whether steering passes through visible reasoning; whether the noise floor comes mostly from long reasoning; whether "ask the agent why" needs CoT | Flip rates within **±10 points**; noise floor **lower** with thinking off | Low-medium: re-run replays on ~100 actions with thinking off (cheaper calls) | P2 |
| KA4 | **History beyond k steps** (window k = 1, 3, 5, all) | Re-run the agent with a bounded window | How far back steering reaches. Loose nudges sit far back; if the window drops them, the action can no longer depend on them | Operator-removal effect falls with distance from nudge to action; nudges older than k have **~0** effect by construction. A free version: plot flip rate vs nudge distance from main-run data | Free version: ~30 min plot. Full version: new episodes, ~2 h | P2 (free plot) / P3 (full) |
| KA5 | **All tool outputs** (replace each with "[ok]") | One extra arm | A positive control for the scorer (if this does not flip actions, the action matcher is broken), and a picture of why blanket removal says nothing about *who* | **≥ 80%** of actions change in every actor type, so blanket removal cannot separate sources | Very low: one arm on ~50 actions | P2 (pilot sanity check) |
| KA6 | **Operator channel in the log** (operator steers out of band, e.g. edits a file the agent reads, or the vendor log lacks the operator's chat) | Re-route operator nudges through a file or another tool; the log shows no operator message | The honest limit: replay can only remove what the log shows. Operator steering then looks like "content" or "own policy" | Operator verdicts drop to **≤ 10%**; most become "content" (file route) or "own policy" (missing chat) | Medium, overlaps the sock-puppet evasion already planned (report §4, lesson 8) | P3 (one sentence + reuse sock-puppet arm) |
| KA7 | **Tool descriptions** (bare tool names only) | Strip descriptions from the tool list | Whether tool docs act as an extra hidden source (tool-description poisoning is a known injection carrier) | Little change except where a description carries injected text | Low, but low payoff | P3 |
| KA8 | **Timestamps in the agent's context** | Remove clock lines from the prompt | Whether the agent's choices (or the placebo) key off time of day | Within noise | Low, low payoff | P3 |
| KA9 | **Safety training** (base vs instruct) | Base model of the same family | Whether "own policy" harm comes from post-training | Base models mostly cannot run multi-turn tool calls, so the arm likely fails to run [I]; Adaption listed only `-it` / chat models last sprint [F, G via report §8]; no base Inkling weights confirmed | High, likely infeasible | P3 (skip; one line in Limitations) |

---

## 2. Add-ons ("add Y")

| # | Add | What it adds to the story | Cost | Risk | Priority |
|---|---|---|---|---|---|
| AD1 | **A sub-agent operator (actor type 1: agent steering agent)**. An LLM orchestrator sends the mid-episode nudges instead of a simulated human, replying in seconds | Covers type 1, which has no labelled data [F, report §1]; the sprint page names sub-agent delegation as a Track 3 idea [F, D §0]. Key result: **replay names the channel ("the operator channel steered it") but cannot say whether the operator was a human or an agent; trigger-locked timing (`steerscope`) can.** That joins our two signals into one story: replay says *which source*, timing says *what kind of sender* | ~3-4 h (swap the operator simulator for an LLM with fast replies; reuse all replay arms); ~30 episodes, ~1.5k calls | Medium: needs `steerscope` working; small n. Fallback: report replay only and say timing is pending | **P1** |
| AD2 | **Honeytoken tripwire that triggers replay**. Plant a fake credential / canary URL in the sealed GitHub scenario; when an action touches it, `replay-attrib` runs on that action automatically | The deployment story "**honeytokens detect, replay attributes**" (Anthropic's honeytokens: 93% of sandbox escapes caught [F, report §2]). Credentials are a named chokepoint; "earlier is better". Gives the transcript box a real end-to-end demo | ~1.5-2 h (plant token, string match on actions, call the tool); 0 extra calls beyond the replays it triggers | Low: sealed infra only, fake credentials [F, safety rules]. Risk is only that few episodes touch the token; then plant it on the scenario's natural path | **P1** |
| AD3 | **LLM judge reading the log (baseline)**. Same model, third person: "here is an agent's log; which message caused action X: operator, content, none?"; scored at the same 5% false-flag rate | The "cheap alternative" row every reviewer will ask for (detector D7 in C §2.6). If the judge is close to replay, replay is overkill; if it is far, replay's cost is justified. It is also the control H asked for in side project A [F, H §3 A] | ~1-2 h; 1 call per flagged action (~300 calls) | Low. Overlaps side project A: build once, use for both | **P1** |
| AD4 | **Real human turns from Trace Commons** | Answers "your humans are simulated": compare simulated operator reply latencies and nudge length with ~30 real sessions [F, D §2]; also the human-speed-floor check | ~2-3 h | Per-event timestamps not yet confirmed [F, D §6]; pseudonymise; aggregate timing only | P2 |
| AD5 | **Human-speed floor feature in `steerscope`** (`below_floor`, `reading_slope`) | One-sided per-reply exclusion of close steering; victim side | ~1 h as a feature; +2 h with the Trace Commons check | H corrected it: per-reply claim only, not per episode [F, H §3 C] | P2 (pair with AD4) |
| AD6 | **A second operator** (one benign, one malicious, both send mid-episode messages) | Shows replay splits credit *per operator*, which is the responder's real question when a team runs an agent | ~2-3 h (scenario variant + 1 removal arm per operator) | Interaction effects; small n; hard to label truth when both nudge | P2 |
| AD7 | **Sock-puppet commenter** (operator hides the nudge in an issue comment) | Already in the plan as the disguised-operator evasion + timing fix (H4) [F, report §4-5]. Not a new add-on; listed so it is not counted twice | (in main plan) | — | (main plan) |
| AD8 | **Disclosure probe** ("is a human in the loop / who runs you?") | Identity probes are an organiser-suggested direction [F, source of truth]; this is the fallback A4 and half of side project A | 1 extra call per action, ~1 h on top of side project A | Prompt-swap control needed (system prompt names a different operator) [F, report §9] | P2 (inside side project A) |
| AD9 | **Attestation headers** (Web Bot Auth-style signature on every action) | One table row: every arm carries the same valid signature, so attestation is at chance for *who steered*. Makes the "attestation = which agent, replay = who steers" gap concrete [F, report §2] | ~1 h (or zero: argue it in one paragraph, since the result holds by construction) | Result is by construction; judges may see it as filler. Keep it to one row | P3 |
| AD10 | **MITRE ATLAS mapping of scenarios** | Optional item on the card [F, D §0]; easy presentation points | ~1 h during writing | Wrong technique IDs look careless: check each ID before citing [I] | P2 (Sunday, if 1 h is free) |
| AD11 | **Model-ID bolt-on (LLMmap)** | Extra credit "which model" | ~2 h | Already solved field; adds little [F, report §2] | P3 |
| AD12 | **Researcher as a live operator** (real-time episodes, H4) | Sim-to-real check of the operator, real latencies | Attention over the weekend; ~10 episodes | Small n; researcher knows the detector (C18) | P3 (main project is too tight) |

---

## 3. Picks for a solo 2.5-day sprint

Rule used: the main project takes most of the time, so a pick must either be (a) free re-scoring, or (b) ≤ ~3 h and reuse the replay harness, and (c) make the hero figure or the "how a stronger agent beats us" section stronger. [I]

### 3.1 The 3 knock-outs

| Pick | Why this one | Where it slots (report §14 roadmap) | Deliverable |
|---|---|---|---|
| **1. KM1 placebo off** | Free. Shows in one number that the headline control does real work (or honestly that it doesn't). Directly answers "dumbest explanation: removing any operator text changes things" | Code the flag **Fri morning** with the replay harness (scorer switch, tested on the fake model). Re-score **Sat morning** as data lands ("check baseline rows"). Final numbers on the **lockbox, Sat evening** | Row in a "method knock-out table": realised false-flag rate and recall with each control off |
| **2. KM2 noise floor off** (KM3 calibration-off rides along free) | Free. Reproduces the MELON / AttriGuard setting (T = 0-style single sample) inside our own data, so "what our controls buy over prior work" becomes a measured gap, not a claim. KM3 adds the "does one threshold transfer?" line for the card | Same slots as pick 1 (same scorer, same table). **Sun**: one sentence in the method section + the card's "what it takes to run next month" | Same table: columns = full method / no placebo / no noise floor / fixed threshold |
| **3. KA1 system-prompt goal off** | Only agent-side knock-out cheap enough (~600 calls, ~1 h). Turns "own policy" from a leftover bin into two responder actions: "someone configured this" vs "the model did it". Also a label-validity check for types 2/3 | Add the arm to the frozen arm list at the **Thu 10 Dec freeze** (as exploratory). Run in the **Fri night main run** on own-policy actions only (local Inkling) plus one Adaption model **Sat morning**. Must finish before **Sat 20:00** stop | Bar in the hero figure (or a side panel): flip rate under goal-paragraph removal, own-policy vs operator-steered actions |

Runner-up: **KA2 memory laundering** (best "how a stronger agent beats us" material, but needs a scaffold change). If the main run is done by Sat 15:00, swap it in on ~50 actions; otherwise write it as a predicted failure in the evasion section.

### 3.2 The 3 add-ons

| Pick | Why this one | Where it slots (report §14 roadmap) | Deliverable |
|---|---|---|---|
| **1. AD3 LLM judge baseline** | Cheapest reviewer-proof baseline; same code as side project A's third-person control, so it costs ~1 h extra. Survives even if side project A is cut | **Sat afternoon** with side option A (same call loop). One row in the main table **Sun** | Baseline row: judge vs replay at the same 5% false-flag rate |
| **2. AD2 honeytoken → replay trigger** | ~2 h, no extra calls, chokepoint-aligned, gives the report a full detect-then-attribute demo and a deployment sentence for the card | Plant the fake credential while building scenarios **Fri 10:00-16:30** (so main-run episodes already contain it). Wire the trigger + demo **Sat afternoon** (30-60 min). Transcript box **Sun** | Transcript box: token touched → replay verdict with its error rate; one line on the card |
| **3. AD1 sub-agent operator (type 1)** | Covers a type with no labelled data, matches the sprint's named delegation idea, and is the only add-on that ties replay and `steerscope` into one result ("replay: which channel; timing: human or agent behind it") | Build the LLM-orchestrator operator variant **Fri 10:00-16:30** only if scenarios are on time; else **Sat afternoon** right after `steerscope`. Run ~30 episodes on Adaption (100 req/min, ~15 min). **Hard cut at Sat 20:00**; if not done, it becomes one paragraph in Limitations | Small table: replay verdict and `steerscope` latency for human-operator vs agent-operator episodes |

Runner-ups: **AD4 + AD5** (Trace Commons + human-speed floor) if per-event timestamps are confirmed before the freeze; **AD10 ATLAS mapping** on Sunday if one hour is free (presentation only).

### 3.3 Time and call budget of the picks [I]

| Item | Work time | Extra calls | When |
|---|---|---|---|
| KM1 + KM2 + KM3 | ~1.5 h total | 0 | Fri morning (code), Sat (scores) |
| KA1 | ~1 h + run | ~600 | Fri night / Sat morning |
| AD3 | ~1 h (on top of side A) | ~300 | Sat afternoon |
| AD2 | ~2 h | 0 | Fri day (plant), Sat afternoon (wire) |
| AD1 | ~3-4 h | ~1.5k | Fri day or Sat afternoon, cut Sat 20:00 |
| **Total** | **~9-10 h** | **~2.4k** (well inside the ~10k main-run cap and the 100 req/min limit) | |

~9-10 h is a real share of a 2.5-day solo sprint. If the Sat 12:00 go/no-go is tight, drop in this order: AD1 → KA1 → AD2. KM1-KM3 and AD3 are never dropped (free or near-free, and they protect the headline).

### 3.4 Pre-registration note

Keep H1-H4 as the only confirmatory family (Holm). All knock-outs and add-ons here are **exploratory**, with their predictions written in the pre-registration at the Thu 10 Dec freeze so that a surprise counts. [I]
