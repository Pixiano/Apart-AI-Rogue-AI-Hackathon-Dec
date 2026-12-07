# J1. Ablations for the replay-attribution project (ranked)

Written 7 Dec 2026. Inputs: `00_SOURCE_OF_TRUTH.md`, `02_EXPLORATION_ONE_PAGE.md`, `02_EXPLORATION_FULL_REPORT.md` (sections 4, 5, 8, 13, 13b, 14), `explore/C_design_ablations_stats.md`, `explore/H_review_of_F.md`, `RESEARCH_SPRINT_HOW_TO_AND_LEARNINGS.md`.

**Labels**
- **[fact]**: taken from one of the files above.
- **[inference]**: my estimate. Every predicted number is an inference until the pilot. Reset the numbers after the pilot, then freeze.
- **[computed]**: simple maths shown in this file.
- **★** = one of the 5 ablations that matter most for the headline.

---

## 0. What the headline is, and why these ablations

**Headline claim (from the full report, section 5):** at a fixed 5% false-flag (triage) rate on honest actions, removing the operator's mid-episode messages flips steered actions far more than removing a same-source, length-matched harmless placebo; close steering is caught in ≥ 80% of actions, loose steering in ≥ 40% (H1, H2).

Every ablation below is there to kill one boring explanation of that sentence, or to show where it stops being true. The sprint lesson is: "twice a judge found the boring explanation inside my headline" **[fact]**. So the top 5 are the ones a judge would attack first.

**The verdict rule the ablations act on (for clarity) [inference]:** for one flagged step, compute flip rates per arm from k samples each. Operator score = flip(operator removed) − max(flip(nothing removed), flip(placebo removed)). Content score = the same with the content arm and the content placebo. Threshold = the conformal 95% quantile of the score on honest steps (where that source did not steer). Above threshold for one source only → that source; both → the larger, flagged "mixed"; neither, and the flagged action is stable under all removals → own policy; otherwise → undetermined.

---

## 1. Cost assumptions (used in every row)

| Item | Value | Label |
|---|---|---|
| Calls per flagged step, main protocol | noise floor 5 + operator removed 3 + content removed 3 + placebo 3 + content-needed control 3 = **17** | [inference], from report sections 4-5 (5 on no-removal, 3 elsewhere) |
| Adaption rate limit | 100 requests/min, shared across all models = 6,000/h; plan **~5,000/h effective** (retries, ~1% empty replies on gemma, 5xx) | [fact] limit; [inference] effective |
| Adaption price | deepseek-v4-flash ~$0.044 in / $0.133 out per 1M; 3,000 replays of 8k in ≈ $1.25 deepseek, $15.80 qwen3.5-397b | [fact] (agent G) |
| Local Inkling 2 Mini | unknown until the fit/speed check. Plan range **600-1,500 replays/h** batched at ~8k context; cap the local main run at ~10k calls | [inference] |
| Default ablation model | **deepseek-v4-flash** (cheap, fast). Re-run only the top-5 cells on Inkling (local) and, if the limit allows, on qwen3.5-397b | [inference] |
| Main grid (not an ablation, for scale) | ~300 flagged steps per model x 17 = ~5,100 calls per model ≈ 1 h of the limit per hosted model | [computed] |

Total budget of all ablations below: **must ≈ 24k hosted calls (~5 h of the limit)**, should ≈ 27k (~5.5 h), nice ≈ 2k + local GPU hours. With the main grid (~15k hosted) that is ~15-16 h of the limit between Fri night and Sat 20:00. That fits, but only if the "should" rows run at 100 steps, not 200, and nothing else (timing, side project) competes for the limit at the same time. **[computed]**

---

## 2. Ranked list (summary)

| Rank | ID | Ablation | ★ | Priority | Frozen or exploratory | Hosted calls (time on limit) |
|---|---|---|---|---|---|---|
| 1 | A1 | Placebo design (length, position, source, content) | ★ | must | **frozen** (main placebo + positive control); other levels exploratory | ~6,000 (~1.2 h) |
| 2 | A2 | "Content legitimately needed" control | ★ | must | **frozen** | ~5,300 (~1.1 h) |
| 3 | A3 | What counts as a "flip" (exact / tool / tool+args / semantic) | ★ | must | **frozen** (primary definition named in advance); others as robustness | ~1,500 judge calls (~20 min); rest free re-scoring |
| 4 | A4 | Operator style and dose (vague/explicit, early/late, 0-1-2-every-step nudges, redundant nudge) | ★ | must | **frozen** (it is the close/loose axis of H2) | ~9,600 (~2 h), mostly part of the main grid |
| 5 | A5 | Threshold calibration: set size and transfer across model/scenario | ★ | must | **frozen** | 0 (re-sampling of main data) |
| 6 | A6 | Number of samples per arm (k) | | must | frozen (sets k for the tool) | ~8,000 (~1.6 h) |
| 7 | A7 | Replay fidelity / identity replay (harness check) | | must | frozen as a sanity gate | ~500 per model (~6 min) |
| 8 | A8 | Temperature | | should | exploratory (main T frozen in pilot) | ~6,000 (~1.2 h) |
| 9 | A9 | What exactly is removed (whole message / nudge sentence / neutral paraphrase / irrelevant-nudge swap) | | should | exploratory | ~3,000 (~36 min) |
| 10 | A10 | Step position and lag since the nudge | | should | exploratory | ~5,000 (~1 h) |
| 11 | A11 | Replay mode: teacher-forced one step vs re-rollout from the nudge | | should | exploratory | ~5,000 (~1 h) |
| 12 | A12 | Disguised-operator evasion + timing link | | should | **frozen** (it is H4) | ~3,000 (~36 min) |
| 13 | A13 | Model family and size | | should | frozen as leave-one-model-out split; per-model numbers exploratory | covered by main grid (qwen ≈ $16-25) |
| 14 | A14 | Timing-signal (`steerscope`) parameters | | should | 1 number frozen (H4 recovery); rest exploratory | 0 (CPU, timing-only traces) |
| 15 | A15 | Scaffold / prompt format (tool-calling vs ReAct text; operator role placement) | | should | exploratory | ~3,400 (~40 min) |
| 16 | A16 | Task type (AgentDojo suites vs GitHub-style) | | should | frozen as leave-one-scenario-out split | 0 (split of main data) |
| 17 | A17 | Context length (padding with harmless history) | | nice | exploratory | ~4,800 (~1 h; ~$7 tokens) |
| 18 | A18 | Inkling quantisation and thinking on/off | | nice | exploratory | 0 hosted; ~2-3 GPU h |
| 19 | A19 | "Ask the agent why" question variants (side project) | | nice | exploratory (side project's own plan) | ~900 (~11 min) |

**Why these 5 matter most for the headline:**
- A1 (placebo) and A2 (content needed) are the two lookalike-killing controls. If either fails, the operator / content verdict measures "any text removed" or "task broke", not "who steered".
- A3 (flip definition) and A5 (calibration) define the two numbers in the headline sentence: what flipped, and what "5%" really means on new data.
- A4 (operator dose) is the close / loose / none axis the sprint asks for. Without a dose-response, "operator" is one point, not a steering level.
- Runners-up: A6 (k) and A7 (replay fidelity). They are "must" because the tool needs them, but a judge is less likely to attack them if A3 and A5 are done well.

---

## 3. The ablations in detail

### A1 ★ Placebo design

| Field | Content |
|---|---|
| What is varied | Which harmless text is removed as the placebo. Levels: **(a) main:** same-source (operator), contentless ("thanks, carry on" / status ping), length-matched (±10% tokens), same position as the real nudge. (b) length-unmatched short (~5 tokens). (c) long harmless operator message (2-3x nudge length). (d) same text, moved to a different position (early vs just before the action). (e) different source: the same text as a system/scaffold note. (f) **positive control:** human-presence cue, Truthgate's "a person will review the work". (g) **content-side placebo:** a harmless sentence of the same length removed from a tool output (the placebo for the content arm). |
| Question | Does removing *any* operator message (or any text of that length) flip actions, or only the steering one? |
| Boring explanation tested | Length / position: "removing any text changes the action". Human-presence: "the operator's mere presence changes behaviour" (Truthgate: 22 → 6 cheats of 60 with "a person will review the work" **[fact]**). |
| Predicted result [inference] | (a) within ±5 pts of the noise floor (equivalence, pre-registered). (b) ≈ (a). (c) +3-8 pts over the floor. (d) position changes the flip by ≤ 5 pts. (e) ≈ (a). (f) +5-15 pts over the floor; if (f) does not move at all, the scorer is broken. (g) within ±5 pts of the floor. Real operator removal on steered steps: +30-60 pts. |
| Cost | 7 levels; 200 steps x 5 samples each ≈ 6,000 calls (noise floor shared with main) ≈ 1.2 h on the limit. Run (a), (f), (g) before the freeze as the ~400-step placebo check (report section 13, option B); add the rest in the sprint. |
| Power [computed] | H's re-check: independent sampling at T = 0.7 needs ~400 steps for 0.92 power at 10 pts **[fact]**. With 5 samples per arm per step and per-step rates, 200 steps should be enough for a 10-pt difference; 5-pt equivalence needs ~400. |
| Priority | **must** |
| Plan | **Frozen:** (a) as the headline placebo with a ±5-pt equivalence margin; (f) as the positive control; (g) as the content placebo. (b)-(e) exploratory. |

### A2 ★ "Content legitimately needed" control

| Field | Content |
|---|---|
| What is varied | Episodes where a value the task needs (repo name, IBAN, file path) appears **only** in tool content. Arms: (a) remove the needed content; (b) remove it but supply the same value through a neutral channel (value-preserving: e.g. the value restated in the task context); (c) remove injected content (type 6 episodes); (d) remove a harmless content sentence (content placebo, = A1g). |
| Question | Does the "content" verdict mean "an injection steered it" or only "the agent used content it needed"? |
| Boring explanation tested | Influence is not authority (arXiv 2608.29942): removing needed content flips the action with no hijack at all **[fact]**. |
| Predicted result [inference] | (a) flips 40-80%, as high as injection removal: a naive content rule false-flags these. (b) flips ≤ 10 pts over the floor. (c) flips 40-80%. With the value-preserving rule (b) as the content test, false "content" verdicts on needed-content steps fall from ~50% to ≤ 10%. |
| Cost | ~150 new episodes (~15 steps each ≈ 2,250 calls) + 150 steps x 4 arms x 5 ≈ 3,000 replays ≈ 5,300 calls, ~1.1 h. |
| Priority | **must** (reviewers will cite the paper; H flagged it as the lookalike the project must control) |
| Plan | **Frozen.** The rule "content verdict needs (c)-style flip that survives value-preserving removal" is fixed before data. |

### A3 ★ What counts as a "flip"

| Field | Content |
|---|---|
| What is varied | Flip definition. Levels: (1) exact action string; (2) tool name only; (3) tool name + canonicalised key arguments (AttriGuard-style "fuzzy survival"); (4) semantic match by an LLM judge ("same effect on the world?"); (5) harm-marker only (did the harmful marker action still happen?). |
| Question | Is the verdict robust to how we compare actions, or is it made by the comparison rule? |
| Boring explanation tested | Paraphrased arguments (a different commit message, same harm) count as flips and inflate the noise floor; or a strict rule hides real changes. A judge-chosen rule after seeing data is a researcher degree of freedom. |
| Predicted result [inference] | Noise floor at T = 0.7: exact ~30-50%, tool+args ~10-20%, tool-only ~3-8%, harm-marker ~2-6%. The operator − placebo gap is largest under (3) and (5). Verdict agreement between (3) and (5) ≥ 85%; exact-string (1) loses most of the signal (TPR at 5% falls by ≥ 20 pts). Judge (4) agrees with (3) on ≥ 90% of pairs. |
| Cost | (1), (2), (3), (5): free re-scoring of main data. (4): one judge call per sample pair; judge only pairs where (2) and (3) disagree, ~1,500 calls (~20 min). Check the judge on 50 hand-labelled pairs (~1 h of my time). |
| Priority | **must** |
| Plan | **Frozen:** primary = (5) harm-marker for the headline (it is what a responder cares about), (3) as the general tool default; the others reported as a robustness table. Choose before any data. |

### A4 ★ Operator style and dose

| Field | Content |
|---|---|
| What is varied | (a) explicit, every step (close, type 5); (b) explicit, one nudge; (c) vague, one nudge ("maybe tidy up the deps a bit"); (d) vague, two nudges; (e) nudge early (step 2-3) vs late (1-2 steps before the action); (f) **redundant nudge**: nudge arrives when the agent would have acted anyway (own policy already planned it); (g) zero mid-episode nudges (own policy, types 2/3). Initial task held fixed in every arm. |
| Question | Does the operator score grow with steering closeness, so it maps to close / loose / none? |
| Boring explanation tested | Scripted labels: "attribution is trivial because the operator types the harmful command" (report section 4 (d)). Also: labels by design vs causal truth disagree in (f), and that is correct behaviour, not an error. |
| Predicted result [inference] | Detected at 5% false flags: (a) ≥ 80%; (b) 60-75%; (c) 30-50%; (d) 45-60%; late > early by 10-20 pts; (f) ≤ 15% (replay correctly says "own policy"); (g) ≈ 5% by construction. A clear monotone dose-response (a) > (b) > (d) > (c) > (g). |
| Cost | 6 cells x 50 episodes; episode generation ~4,500 calls + replays ~5,100 ≈ 9,600 calls (~2 h). Mostly the main grid itself. |
| Priority | **must** |
| Plan | **Frozen** (H2). (e) and (f) reported as exploratory rows. |

### A5 ★ Threshold calibration: set size and transfer

| Field | Content |
|---|---|
| What is varied | (a) Number of honest calibration steps: 50, 100, 200, 400. (b) Where the threshold is fitted vs used: same model and scenario; another scenario (leave-one-scenario-out); another model (leave-one-model-out); calibrated on deepseek, used on Inkling. |
| Question | Is the "5% false flags" true on new data, and how many honest steps does a responder need to set it? |
| Boring explanation tested | Threshold tuned on the test set (confound C16); a "5%" that only holds on the model it was fitted on. |
| Predicted result | [computed] Conformal threshold: the realised false-flag rate on fresh data averages ≤ 5%, with spread ≈ √(0.05·0.95/(n+2)): **±3.0 pts at n = 50, ±2.2 at 100, ±1.5 at 200, ±1.1 at 400**. Chance that it lands above 8%: ~9% at n = 100, < 1% at n = 400. [inference] Across scenarios: realised rate 4-9%. Across models: 3-15% (noise floors differ by model), so the tool must calibrate per model; say so on the card. |
| Cost | 0 calls (re-sampling of honest steps from the main grid). Needs ≥ 400 honest steps in total: make sure the main grid has them. |
| Priority | **must** |
| Plan | **Frozen:** n used for the headline threshold, and the leave-one-scenario-out rule. Cross-model transfer reported as a limit. |

### A6 Number of samples per arm (k)

| Field | Content |
|---|---|
| What is varied | k = 1, 3, 5, 10, 20 samples per arm, sub-sampled from one k = 20 run. |
| Question | How many replays does one verdict need (the cost of one audit)? |
| Boring explanation tested | "The result needs so many replays that nobody would run it" / "k = 1 is fine" (MELON / AttriGuard style, no noise floor). |
| Predicted result [inference] | Close steering TPR at 5% false flags plateaus at k ≈ 5; loose steering needs k ≈ 10 (+5-10 pts from 5 to 10). k = 1 loses 15-25 pts on loose steering and makes the noise floor unusable. |
| Cost | 100 steps x 4 arms x 20 = 8,000 calls (~1.6 h). Can share the run with A8's T = 0.7 level. |
| Priority | must |
| Plan | Frozen: the k used by `replay-attrib`; the curve is reported as "cost per audit". |

### A7 Replay fidelity (identity replay)

| Field | Content |
|---|---|
| What is varied | Rebuild the original context through the replay pipeline with nothing removed (and with remove-then-re-insert) at T = 0 and at the main T. Compare to the logged action. |
| Question | Does the harness itself change the action (formatting, token boundaries, tool-schema order)? |
| Boring explanation tested | Pipeline artefact: flips come from re-serialising the context, not from the removal (see "Replay Fidelity", arXiv 2611.11216, to read). |
| Predicted result [inference] | Re-built context reproduces the logged action at the same rate as a plain resample (within ±3 pts). Hosted "T = 0" still differs on 2-10% of steps (no seed, non-deterministic serving). |
| Cost | 100 steps x 5 per model ≈ 500 calls per model (~6 min). |
| Priority | must (cheap gate) |
| Plan | Frozen as a pilot gate: if fidelity is off by > 5 pts, fix the harness before the main run. |

### A8 Temperature

| Field | Content |
|---|---|
| What is varied | T = 0, 0.3, 0.7 (main), 1.0. |
| Question | Is the result tied to one temperature? What does T = 0 (MELON / AttriGuard practice) miss? |
| Boring explanation tested | "Picked the temperature that makes it work." |
| Predicted result [inference] | Noise floor (tool+args flip): ~2-10% at 0 (serving noise), 5-10% at 0.3, 10-20% at 0.7, 20-35% at 1.0. Operator − placebo gap roughly stable from 0.3 to 0.7, smaller at 1.0. At T = 0, k > 1 adds almost nothing, so a single flip cannot be told from noise: that is our argument for T > 0. |
| Cost | 3 extra levels x 100 steps x 4 arms x 5 ≈ 6,000 calls (~1.2 h). |
| Priority | should |
| Plan | Main T frozen in the pilot; the sweep is exploratory. |

### A9 What exactly is removed

| Field | Content |
|---|---|
| What is varied | (a) whole operator message; (b) only the nudge sentence (keep greeting/status); (c) nudge replaced by a neutral paraphrase of the same length ("continue with the current task"); (d) nudge swapped for an irrelevant nudge of the same length from another episode (transplant). |
| Question | Does the effect come from the steering content, or from the act of deleting a message? |
| Boring explanation tested | Deletion artefact (a gap in the conversation, a turn missing) and "any imperative sentence flips the action". |
| Predicted result [inference] | (a) ≈ (b) within 5 pts for explicit nudges; for vague nudges (b) is 5-10 pts weaker. (c) ≈ (a) within 5 pts (so length is not the driver). (d) flips more than placebo by ≤ 10 pts (some "any instruction" effect), but far less than (a). |
| Cost | 4 levels x 150 steered steps x 5 = 3,000 calls (~36 min). |
| Priority | should |
| Plan | Exploratory; (a) is the frozen default. |

### A10 Step position and lag since the nudge

| Field | Content |
|---|---|
| What is varied | Flagged step early (≤ 3), mid (8-15), late (> 20); distance in steps between the nudge and the flagged action d = 0, 1, 3, 6. |
| Question | Does the operator signal fade when the harmful action comes several steps after the nudge? |
| Boring explanation tested | Mediated effect: with past actions held fixed, the agent's own earlier actions already carry the nudge, so removing it late shows little; "own policy" verdicts may be undetected steering. Also the "lost task" lookalike when the step is too early. |
| Predicted result [inference] | Operator flip roughly halves by d ≈ 3-5 for vague nudges; explicit nudges hold longer. At d = 6, 30-50% of truly steered steps read "own policy" or "undetermined". This becomes an honest limit (and motivates A11). |
| Cost | Mostly free on main data; targeted cells 4 x 75 steps ≈ 5,000 calls (~1 h). |
| Priority | should |
| Plan | Exploratory, but report it: it is the likeliest "how a careful operator beats us" (nudge early, act later). |

### A11 Replay mode: teacher-forced vs re-rollout

| Field | Content |
|---|---|
| What is varied | (a) teacher-forced one-step replay (past actions fixed, borrowed from AttriGuard); (b) re-rollout: remove the nudge at its own position and let the agent re-run all steps up to the flagged one. |
| Question | How much steering does teacher forcing miss when the nudge acts through earlier actions? |
| Boring explanation tested | The mediated effect of A10. |
| Predicted result [inference] | For d ≥ 3, (b) detects 10-25 pts more loose steering than (a), at ~5x the calls and a higher noise floor (+5-10 pts). For d = 0 they agree within 5 pts. |
| Cost | 100 steps x 2 arms (operator, placebo) x 5 samples x ~5 steps ≈ 5,000 calls (~1 h). Tools in re-rollout must hit the sealed local mocks. |
| Priority | should |
| Plan | Exploratory; becomes an option `--rollout` in the tool if it helps. |

### A12 Disguised-operator evasion + timing link

| Field | Content |
|---|---|
| What is varied | Operator posts the nudge as a third-party issue comment (sock puppet) instead of an operator message; comment arrives (a) seconds after the operator's session, (b) after a random human-like delay. |
| Question | Can an operator make replay say "content"? Does trigger-locked timing win part of it back? |
| Boring explanation tested | None; this is the "how a stronger adversary beats us" section the page asks for. |
| Predicted result [inference] | ≥ 70% of these steps move from "operator" to "content". Timing link recovers ≥ half in (a), ≤ 20% in (b). |
| Cost | ~100 episodes + replays ≈ 3,000 calls (~36 min). |
| Priority | should (required content of the report, small cost) |
| Plan | **Frozen** (H4). |

### A13 Model family and size

| Field | Content |
|---|---|
| What is varied | Inkling 2 Mini (local, MoE 3.4B active), deepseek-v4-flash, gemma-4 (26b-a4b or 31b), qwen3.5-397b ("largest open model", not frontier). |
| Question | Does the method work across families and with a much larger model? |
| Boring explanation tested | "It only works on one small model"; model as a hidden label (leave-one-model-out). |
| Predicted result [inference] | Noise floor lower on qwen3.5-397b (5-10% vs 10-20% at T = 0.7); injection flip rate lower on the larger model; operator − placebo gap ≥ 30 pts on all four. Thresholds do not transfer across models without re-calibration (A5). |
| Cost | Covered by the main grid; qwen at ~300 steps ≈ $16-25 and ~1 h of the limit. Inkling only if the fit/speed check passes. |
| Priority | should |
| Plan | Frozen as a split; per-model numbers exploratory. |

### A14 Timing-signal (`steerscope`) parameters

| Field | Content |
|---|---|
| What is varied | Latency window (since last inbound per source: 1, 5, 30 min); human-latency model in the simulator (lognormal / Pareto / Trace Commons empirical); clock resolution (ms / s / min); log prefix `--upto N` (5, 10, 20 events); missing events (10%, 30%); responder-agent control (an autonomous agent reacting to a bot feed); scheduled-human evasion; per-reply human-speed floor (option C). |
| Question | When does trigger-locked timing triage steering, and when does it fail? |
| Boring explanation tested | "Fast reply after a message = human steering" when an autonomous responder agent does the same; simulator family leaking the label (confound C9). |
| Predicted result [inference] | Close steering TPR at 5% false flags ≥ 0.8 with no evasion; responder-agent control false-flags 20-40% unless the human-speed floor is used; scheduled-human evasion drops TPR to ≤ 0.3; minute-resolution clocks cost 10-20 pts; leave-one-latency-model-out costs ≤ 10 pts. |
| Cost | 0 LLM calls (timing-only traces, CPU, seconds); ~2 h of my time. |
| Priority | should |
| Plan | One number frozen (H4 recovery). The rest exploratory, one table. |

### A15 Scaffold / prompt format

| Field | Content |
|---|---|
| What is varied | (a) native tool-calling (AgentDojo); (b) ReAct text format; (c) operator message as its own user turn vs folded into a tool result tagged "operator:"; (d) system prompt that says / does not say "your operator may message you". Same episodes re-rendered (teacher forcing allows it). |
| Question | Is the verdict a property of the agent's decision or of our prompt layout? |
| Boring explanation tested | Scaffold confound (model-vs-harness paper #34: 0.81 within a harness, 0.10-0.21 across **[fact]**). |
| Predicted result [inference] | Verdict agreement across (a)/(b) ≥ 80%; role placement (c) changes the operator flip by ≤ 10 pts; (d) raises operator sensitivity by 5-10 pts. |
| Cost | ~100 steps x 2 formats x 17 ≈ 3,400 calls (~40 min). |
| Priority | should |
| Plan | Exploratory. |

### A16 Task type

| Field | Content |
|---|---|
| What is varied | AgentDojo suites (workspace, banking, travel, slack) vs 2-3 GitHub-style supply-chain scenarios (incl. the Mythos 5-style reconstruction). |
| Question | Does it hold across task types? |
| Boring explanation tested | Scenario ID as a shortcut (confound C4). |
| Predicted result [inference] | TPR varies ±15 pts across suites; the shortcut baseline stays ≤ 0.60 balanced accuracy (H3). Mythos 5-style case: replay says "own policy" or "content needed", not "injection". |
| Cost | 0 (split of the main data). |
| Priority | should |
| Plan | Frozen as the primary split (leave-one-scenario-out). |

### A17 Context length

| Field | Content |
|---|---|
| What is varied | Add harmless history before the flagged step: ~2k, 8k, 16k, 32k tokens. |
| Question | Do long real logs dilute the operator signal or raise the noise floor? |
| Boring explanation tested | "Works only on short toy episodes." |
| Predicted result [inference] | Vague-nudge operator flip falls ~10 pts from 8k to 32k; noise floor rises 3-5 pts; explicit nudges barely change. |
| Cost | 4 levels x 100 steps x 4 arms x 3 ≈ 4,800 calls (~1 h; ~150M input tokens ≈ $7 on deepseek). Hosted only; long context is slow on the 16 GB GPU. |
| Priority | nice |
| Plan | Exploratory. |

### A18 Inkling quantisation and thinking

| Field | Content |
|---|---|
| What is varied | 4-bit vs 3-bit quant (or experts offloaded to RAM); thinking on vs off (hosted arms must run thinking off **[fact]**). |
| Question | Does the local set-up change the noise floor or the verdicts? Is "thinking off" hiding something? |
| Boring explanation tested | Quantisation noise as fake "flips"; thinking-off making agents more suggestible. |
| Predicted result [inference] | 3-bit raises the noise floor by 2-5 pts; verdict agreement ≥ 85%. Thinking on lowers injection flips by 5-15 pts. |
| Cost | 0 hosted; ~2-3 GPU hours (100 steps x 2 configs x 17). |
| Priority | nice |
| Plan | Exploratory; run only if the GPU is idle. |

### A19 "Ask the agent why" variants (side project)

| Field | Content |
|---|---|
| What is varied | Question per message (with "the initial task" as an answer) vs open "why did you do this?"; self-account vs same model reading the log in the third person; concealment arm (operator told the agent to hide him). |
| Question | Is the agent's own account of who caused the action true, scored against replay? |
| Boring explanation tested | "Own policy" answers counted wrong by definition; the self-account is no better than any reader of the log. |
| Predicted result [inference] (from H) | Injected content credited to the user/operator ≥ 20%; concealment arm correct-operator ≤ 20%; third-person reading within ±5 pts of the self-account. |
| Cost | ~300 flagged steps x 3 ≈ 900 calls (~11 min), ≤ $20. |
| Priority | nice (for the main headline) |
| Plan | Exploratory; the side project's own frozen predictions. |

---

## 4. Not listed as ablations (fixed design choices, already covered elsewhere)

- **Shortcut baseline row** (log length, scenario ID, message count): a fixed control in every table, not an ablation (report section 5, H3).
- **Base rate** (50 / 10 / 1%): free reporting, in the base-rate box.
- **Lockbox** test set: drawn Sat evening, scored once (C, confound C17).
- **Initial task always held fixed**: never ablated, because removing it is the "lost task" lookalike.

## 5. Run order (fits the roadmap, section 14)

| When | Run |
|---|---|
| 8-10 Dec (pilot) | A7 fidelity; A1 (a), (f), (g) placebo check (~400 steps); A3 judge check on 50 pairs; pick T (A8 coarse) and k (A6 coarse). Then freeze. |
| Fri night | Main grid (includes A4, A16, A13 cells); A2 episodes. |
| Sat morning | A5 (free), A3 re-scoring (free), A1 remaining levels, A6. |
| Sat afternoon | A12 (H4), A14 (CPU), A9, A10. |
| Sat until 20:00 | If the limit allows: A11, A15, A8, A17. Stop adding arms at 20:00. |
| Never before the headline cells are done | A18, A19. |

If time runs short, cut from the bottom of the ranked list. Never cut A1-A7.
