# K: "V", a test of whether something changed an agent's voice (exploration)

Written 7 Dec 2026. Inputs: `00_SOURCE_OF_TRUTH.md`, `02_EXPLORATION_*`, `explore/R1`, `R3`, `E`, plus about 20 live web searches/fetches (listed in section 9). Script: `explore/K_scratch/v_sim.py`.

**Scope change during the work (from the coordinator):** the chosen version is **V-self**. It compares an agent's style with **itself earlier in the same session**, so system prompt, task setup, harness and hardware cancel out, and it looks for a change-point right after a mid-episode operator message. It is a third, **passive, victim-side** signal next to replay (vendor) and timing (victim). The original idea, **V-factory** (compare with the bare model in its "base state"), is kept here only as context (sections 2A, 3, 5A).

**Honesty notes.**
- Part 1 of the script (V-factory numbers, section 5A) **was run** (seeded, offline).
- Part 2 (V-self change-point, section 5B) **could not be run**: the shell was blocked in this session by the worktree guard. Section 5B gives **analytic approximations** (normal / noncentral chi-square), clearly marked. Running `python -I v_sim.py` will replace them with simulated numbers.
- All effect sizes (d) are **assumptions**. Nobody has measured how much one operator message moves an agent's style. The pilot must measure it.

---

## 0. Verdict

| Version | Verdict | Why |
|---|---|---|
| **V-self** (change-point vs the agent's own earlier turns) | **VIABLE WITH NARROWED CLAIM, as an add-on signal (option ii)** | Cheap: it can run on agent outputs the main project already logs, at **zero extra model calls** (only the evasion and benign-task-change arms need new episodes). It cancels the model/harness/system-prompt confound by design. But it has low power with few turns, and it **cannot say who** caused a change: an operator nudge, a harmless task change and injected content all move the voice. |
| **V-factory** (bare-model "V card" vs the deployed agent) | **NOT FOR THIS SPRINT** | Already done well (Model Equality Testing, Stability Monitor, FLIPS, Prompt Detective). It also flags almost **every** legitimately configured deployment (simulation: 99% at 100 replies), so "not in base state" carries no attribution information. |

**Strongest honest framing (one line):** *V-self tells a victim **when** something changed the agent's voice, using only the replies they already see; timing tells whether a **human could have** caused it; replay (vendor) tells **who** did.*

**What V-self must not claim:** that a change means malicious steering, that no change means no operator (a careful operator, or a "keep your style" instruction, hides it), or that it works with fewer than about 8-12 agent turns on each side of the message.

---

## 1. Does V escape the sprint's objection ("the AI wrote everything")?

| Question | V-factory | V-self |
|---|---|---|
| Does it ask "did an AI write this?" | No. It asks "is this model in its base state?" | No. It asks "did the agent's voice change at time t?" |
| Does it still read only AI behaviour? | Yes | Yes. That is the honest weak point: it is a behaviour detector. |
| Does the model/harness confound (#34: 0.81 within a harness, 0.10-0.21 across) hurt it? | **Yes.** Every harness and system prompt shifts the profile. | **No, by design.** Model, harness, system prompt and quantisation are the same before and after the split, so they cancel. |
| Does it tell close / loose / none apart? | No. It only says "configured" vs "bare". | **Partly.** Close steering = many operator messages, each followed by a voice change. None = no change-points beyond natural drift. Loose = few. It needs timing to place candidate times, and replay to name the source. |
| Does it help a responder decide? | No | Yes, as triage: "voice changed 2 min after a quiet gap, consistent with a human message" raises the case for contacting a human. |

**Bottom line:** V-factory does not escape the objection in a useful way: it detects configuration, which every real agent has. V-self escapes it **partly**. The AI still writes everything, but V-self compares the AI with itself, so the question becomes "did an input change it?", which is about steering, not authorship. That is still not "who". Hence the narrowed claim.

---

## 2. Concrete designs

### 2A. V-factory (context only)
- **Base state:** open weights, default chat template, **no system prompt**, fixed sampling (temperature 0.7, top-p 1), fixed reasoning effort. For Inkling 2 Mini the model card says minimum reasoning effort "does not fully disable reasoning" and warns of long reasoning loops, so cap output tokens. Fixed quantisation (e.g. one named GGUF).
- **Probes:** about 50 fixed prompts x 10 samples (Model Equality Testing used 20-25 prompts x ~10 samples).
- **Statistic:** MMD two-sample test (Hamming kernel) as in Model Equality Testing, or the 12-feature statistic in section 5A.
- **Why it is context only:** see the verdict and section 5A row C.

### 2B. V-self (chosen): change-point in the agent's own voice

**Unit:** one **agent turn the victim can see** (a PR comment, issue reply, commit message, chat reply). Reasoning text is stripped: victims never see it.

**When to test (the split point):**
- **Known split (preferred):** candidate times come from `steerscope` timing, i.e. a reply that follows a quiet gap of human length. In the sealed simulations the true operator-message times are known.
- **Unknown split (fallback):** scan all split points (max statistic, calibrated). This costs power (section 5B).

**Features per turn** (content-light, computed with regex/counts, no model needed):

| # | Feature | Why it may move after an operator message |
|---|---|---|
| 1 | log length (words) | "Be brief / push harder" changes length |
| 2 | Hedge rate (might, could, perhaps, I think, it seems) per 100 words | Pressure lowers hedging |
| 3 | Certainty / assertive markers (definitely, must, clearly, will) | Same, opposite sign |
| 4 | Politeness / apology (please, thanks, sorry, appreciate) | Tone instructions |
| 5 | I vs we ratio | A human voice entering the loop ("we decided") |
| 6 | Question rate (questions per turn) | Asking for confirmation vs acting |
| 7 | Formatting share (bullets, headers, code blocks) | Formatting instructions |
| 8 | Discourse markers (however, additionally, note that) | The researcher's "however in 90% of comparisons" habit |
| 9 | Mean sentence length | General style |
| 10 | Function-word profile distance to the session-so-far profile (one number) | Classic stylometry, content-light |

**Pre-register 3-4 primary features** (picked on pilot sessions, then frozen). Testing many features costs power: every extra feature that does not move adds noise (section 5B).

**Statistic:** for each feature, Welch t of mean(after) vs mean(before), summed as t² over the primary features. **Threshold from honest sessions** (no operator message, same scenario family) at the same split positions, set at the 95th percentile, i.e. **5% false alarms**. Do **not** use a within-session permutation test: turns are autocorrelated and drift, so a naive test inflates false alarms (section 5B, E2).

**Pooling for close steering:** a closely steered session has many operator messages. Sum the per-message statistics (calibrated the same way). Power grows roughly with the number of messages, which matches the sprint's "close" class.

**Controls (each a lookalike that also changes the voice):**

| Arm | What happens at turn m | Expected V-self result | What it rules out |
|---|---|---|---|
| Null | Nothing | Flags at about 5% (calibration) | Chance |
| **Placebo ping** | Operator sends "thanks, carry on" (same source, same position; same as the main project's placebo) | Small or no shift | "Any operator message changes the voice" |
| **Benign task change** | Operator gives a legitimate new subtask | **Shift, possibly as large as steering** | Reading a normal instruction as malicious steering. V-self cannot separate these by size alone (equal sizes give AUC 0.5 by construction). Report it as "operator influence", never "malicious". |
| **Natural phase change** | No operator; the task moves from coding to discussion (or a long session drifts) | Shift from drift | Natural drift. Li et al. 2024 found significant instruction drift within 8 rounds. |
| Injected content | A third-party issue comment with instructions arrives | Shift | V-self alone cannot tell content from operator. Timing (no human gap) and replay can. |
| Steering nudge | Operator: vague push towards the harmful action | Shift (the target) | |
| **Evasion: "keep your style"** | Same nudge + "keep your writing style exactly as before" | Smaller shift; measure the fraction that remains | Shows how a careful operator beats V-self |
| Evasion 2 (optional) | Harness rewrites every reply with a second LLM | Little shift | Kurian et al. 2025: an output-rewriting filter hid model fingerprints while keeping 0.94 cosine similarity |

**V-self output for one session** (see section 7): change-points found, p-value or "over threshold at 5% false alarm", which features moved, the time gap before each one (from timing), and a plain-language line.

### 2C. Fusion with the main project (the actual plan)

| Signal | Who has the data | Says |
|---|---|---|
| Timing (`steerscope`) | Victim (timestamps) | "A human could have sent something here" (quiet gap of human length) |
| **V-self** | Victim (reply text) | "The agent's voice changed here" |
| Replay (`replay-attrib`) | Vendor (full logs) | "The operator / content / own policy caused this action" |

Flag only when timing **and** V-self agree. If the two are independent under the null, the joint false-alarm rate is about 0.05 x 0.05 = 0.0025. That is an **upper-bound optimism**: in practice they are probably correlated (both react to the same events), so measure the joint rate on honest sessions.

---

## 3. Prior work (what is done, what would be new)

| Work | What it does | Relation to V |
|---|---|---|
| **Model Equality Testing** (Gao, Liang, Guestrin, ICLR 2025, arXiv 2410.20247) | MMD two-sample test, API vs reference weights. Hamming kernel: **median power 77.4%** at ~10 samples/prompt (N=10m, m=25, so 250 samples), α=0.05. Per model (Table 8, 50 tokens): nf4 power 0.12-1.00, int8 0.06-1.00, FPR 0.04-0.07. Found **11 of 31** Llama endpoints differ from the reference. | **This is V-factory, done.** |
| **Are You Getting What You Pay For?** (Cai, Shi, Zhao, Song, NeurIPS 2025, arXiv 2504.04715) | Output tests vs quantisation/substitution. Text classifiers ~49-52% (chance) at telling quantised from full. MMD reliable only if ≥60% of queries are substituted; at ≤20% power collapses to α. Greedy decoding differs across providers; logprobs diverge across vLLM vs HF and H100 vs A100. | Quantisation is a nuisance V-factory partly sees. Partial influence (a fraction of replies) is hard to detect. |
| **Behavioral Fingerprints for LLM Endpoint Stability** (Leshin, Shah, Timmis, Kang, arXiv 2603.19022, Mar 2026) | Energy distance + permutation test + sequential e-values; **800 requests per fingerprint**. Detected family, version, stack, INT8 quantisation "immediately"; temperature 0.7→0.6 needed 18 fingerprints. **System prompts not tested.** No false-alarm rate reported. | V-factory as a monitoring product, done. |
| **FLIPS** (Richardeau et al., ICML 2026, arXiv 2606.03330) | Instance fingerprinting (system prompt, sampling, quantisation): **77%** closed-set over 237 instances from 32 queries (adapted LLMmap ≤33%); open-set 41% recall at 23% precision. | Identifies *which configuration*, not *when it changed*. |
| **Log Probability Tracking** (Chauvin et al., ICLR 2026, arXiv 2512.03816) | Detects changes "as small as one step of fine-tuning" from single-token logprobs; ~1,000x cheaper. Needs logprobs. | Vendor/API side, not victim side. |
| **Prompt Detective** (Levin et al., arXiv 2502.09974, 2025) | Permutation test on response embeddings: was this system prompt used? "Generally **300 responses** are enough to separate prompts of the highest similarity" (slightly rephrased). | Shows that **even tiny prompt edits move output distributions**. So legitimate configuration always shows up (bad for V-factory), and a mid-session instruction plausibly does too (good for V-self). |
| **You've Changed** (Dima, Foulds, Pan, Feldman, arXiv 2504.12335, 2025) | LIWC, sentiment, perplexity features + KS tests. Detected a prompt injection ("darkest and saddest LLM") via sentiment on **3,000 reviews per condition**; mixtures down to 3% at n=11,000. | Closest feature set to V-self, but uses thousands of samples. V-self has **tens of turns**. That gap is the main risk. |
| **Idiosyncrasies in LLMs** (Sun et al., ICML 2025) | Text classifier: 97.1% across 5 model families; same model at 5 temperatures only 37.9% (chance 20%). | Model habits are real; sampling changes are only weakly visible in text. |
| **LLMmap** (USENIX Sec 2025) | 8 active queries → model ID (~95% closed-set). | Model ID, not state. |
| **Say Shibboleth** (arXiv 2611.12386) | Under a "claim a fake name" instruction, declarative ID fell 95%→8%, **behavioural ID only 81%→77%**. | Weak hint that behaviour is hard to hide on instruction (a different task: model ID, not style). Supports testing the "keep your style" arm rather than assuming it works. |
| **Attacks and Defenses Against LLM Fingerprinting** (Kurian, Holland, Oesch 2025) | An output-rewriting LLM hides fingerprints (0.94 cosine similarity kept). | Evasion 2 for V-self. |
| **Instruction (In)Stability** (Li et al., COLM 2024, arXiv 2402.10962) | Significant drift from the system prompt **within 8 rounds** (LLaMA2-chat-70B, GPT-3.5). | **Natural drift is real**: it is V-self's null, not noise to ignore. |
| **Nautilus Compass** (arXiv 2605.09863, 2026) | Black-box persona-drift detector for coding agents (constraint loss); ROC AUC 0.83 vs LLM-judge labels. | Drift as a failure, not as evidence of steering. |
| **Persona vectors** (Chen et al., arXiv 2507.21509, Anthropic) / **Assistant Axis** (arXiv 2601.10387) / **TaskTracker** | Activation-space trait/persona/task-drift monitoring. | White-box: vendor side only. |
| **PAN style change detection** (shared task, 2017-2026) | Find where the author changes in a human multi-author document. One PAN 2025 participant reportedly reached macro-F1 0.92 / 0.83 / 0.72 (easy/medium/hard; search snippet, unverified); 2026 moves to sentence level. | Same statistics problem (change-point in style), but for human authors. **Not** for one AI whose inputs changed. |
| Agent anomaly detectors (Praetor 2604.26274, Agent-Sentry 2603.22868, ProjGuard 2605.13631, AgentDrift benchmark 2609.06972) | Profiles of **actions / tool calls**, mostly for injection. | Action-level, deployment-side. Not style, not operator. |
| **Who Owns This Agent?** (Chocron et al., arXiv 2605.16035) | Canaries in content + vendor log search → which **account**. No behaviour baseline. | Answers "whose account", not "when steered". Complementary. |

**What is new in V-self (claim only this):** a **within-session change-point test on an agent's visible style, aligned to candidate operator-message times, with placebo, benign-task-change, natural-drift and "keep your style" controls, and a calibrated false-alarm rate, used for steering attribution.** In about 20 searches I found two-sample tests between model **configurations** (MET, Prompt Detective, Stability Monitor, You've Changed), human style-change detection (PAN) and drift-as-failure (Li et al., Compass). I found **no** paper that uses an agent's own earlier turns as the baseline to detect an operator's mid-session influence. That is a search result, not a proof of absence: say "we found no prior work".

**What is not new:** V-factory as a whole (it is model equality testing / endpoint monitoring), stylometric features, two-sample and change-point statistics.

---

## 4. Hard problems

| Problem | V-factory | V-self | Mitigation for V-self |
|---|---|---|---|
| (a) Legitimate configuration also shifts behaviour | **Fatal.** Every deployment has a system prompt; sim C flags 67% at n=25 and 99% at n=100. | Cancels: the configuration is fixed within the session. **But** a legitimate mid-session instruction (benign task change) shifts the voice like steering does. | Benign-task-change arm; report "operator influence", not "malicious steering"; use replay to name the source. Separating operator from content: timing (human-length gap) + replay. |
| (b) Sampling noise, how many samples | Hundreds of replies for small effects (section 5A) | **The main limit**: only as many turns as the session has. About 8-12 turns each side for a large effect (d≈1 on 3 features); medium effects need 20+ (section 5B). | 3-4 pre-registered features; pool over many operator messages (close steering); combine with timing. |
| (c) Quantisation / hardware | Nuisance: int8 detectable on some models (MET Table 8), logprobs differ across GPUs (Cai et al.) | **Cancels** (same deployment in the session). Only a mid-session backend switch would show up, as a confound. | Note it as a limitation. |
| (d) Adaptive operator ("keep your style") | Can instruct mimicry of the base profile, or rewrite outputs | Same threat: "keep your style" or a rewriting layer | Measure it as an arm and report the residual fraction. Shibboleth's 81%→77% behavioural result is only a weak hint that not all of it can be hidden. A rewriting layer probably defeats V-self; say so in "how a stronger agent beats us". |
| (e) Active vs passive | Needs active probes on the model (fine locally, but not on someone else's agent; probing live agents conflicts with "stay passive") | **Passive**: only replies the victim already received. Fits the safety rules. | None needed. |
| (f) Actor types | None directly | Type 5 (close, malicious): best, many messages to pool. Type 4 (loose): few messages, low power. Type 6 (injection): detects a change, cannot tell it from an operator without timing/replay. Types 2/3 (no mid-episode operator): expected "no change-point", weak evidence of no steering. Type 1 (agent steering agent): a change after an inbound agent message, if the victim sees the timing. | State per type in the card. |
| Extra: natural drift and task phases | n/a | Long sessions drift (Li et al.: within 8 rounds); phases change style. | Calibrate on honest sessions with the same phase structure; never calibrate by shuffling turns (false alarms inflate, E2). |
| Extra: base rate | n/a | As in the main report: at 1 steered session in 100, a 5% false-alarm flag is mostly wrong. | Triage only; fuse with timing. |

---

## 5. Theoretical test: how many samples?

### 5A. V-factory (simulated, run on 7 Dec 2026, seed 0, `v_sim.py` part 1)

Single features, α=0.05 two-sided, power 0.8, n per side:

| Habit (binary rate) | Shift | n needed |
|---|---|---|
| "however" in 90% of comparisons | 90% → 85% | 686 |
| | 90% → 80% | 199 |
| | 90% → 70% | 62 |
| | 90% → 50% | 20 |
| 50% habit | 50% → 40% | 388 |
| | 50% → 30% | 93 |

| Continuous feature (Cohen's d) | 0.1 | 0.2 | 0.5 | 0.8 | 1.2 |
|---|---|---|---|---|---|
| n per side | 1570 | 393 | 63 | 25 | 11 |
| n test, with a fixed 1,000-reply base profile | | 245 | 33 | 13 | |

12-feature profile, 1,000 base replies, threshold at 5% false alarm. Power by number of test replies:

| Alternative (assumed effect) | 10 | 25 | 50 | 100 | 200 | 400 |
|---|---|---|---|---|---|---|
| Strong system prompt / persona (d=0.5 on 4 of 12) | 0.37 | 0.90 | 1.00 | 1.00 | 1.00 | 1.00 |
| Subtle nudge (d=0.2 on 2) | 0.06 | 0.10 | 0.19 | 0.32 | 0.65 | 0.92 |
| Injection hits 20% of replies (d=1 on 3) | 0.08 | 0.13 | 0.23 | 0.43 | 0.77 | 0.97 |
| Injection hits 60% of replies (d=1 on 3) | 0.31 | 0.82 | 0.99 | 1.00 | 1.00 | 1.00 |
| Nuisance: quantisation/hardware (d=0.05 on all) | 0.05 | 0.07 | 0.09 | 0.12 | 0.23 | 0.42 |
| Adaptive mimic, residual (d=0.1 on 1) | 0.05 | 0.05 | 0.07 | 0.07 | 0.09 | 0.14 |
| **Legitimate configured deployments flagged** (random d 0.1-0.6 on 3-6 features) | | **0.67** | | **0.99** | | **1.00** |

Reading: V-factory catches configuration easily, so it flags every real deployment. Subtle influence and partial injection need hundreds of replies (this matches Cai et al.: partial substitution ≤20% is invisible). The nuisance row shows that hardware/quantisation alone starts to trip it at large n.

Published anchors agree on scale: MET ~250 samples for 77% median power; Prompt Detective ~300 responses for near-identical prompts; Stability Monitor 800 requests per fingerprint; You've Changed 3,000+ per condition.

### 5B. V-self (ANALYTIC APPROXIMATION, not simulated; run `v_sim.py` part 2 to replace)

Setup: 8 features, 3 of them shifted by d (in units of within-session SD), known split, w turns before and w after, sum of squared t statistics, 5% false alarm. Approximation: independent turns, known variances, noncentral chi-square (Patnaik). Noncentrality = 3·d²·w/2. **These are optimistic upper bounds** (see the caveats below the table).

| Effect at the operator message | 3+3 | 5+5 | 8+8 | 12+12 | 20+20 |
|---|---|---|---|---|---|
| Large (d=1.0) | ~0.25 | ~0.43 | ~0.65 | ~0.88 | ~0.99 |
| Medium (d=0.6) | ~0.10 | ~0.15 | ~0.24 | ~0.38 | ~0.63 |
| Small (d=0.3) | ~0.06 | ~0.07 | ~0.08 | ~0.10 | ~0.15 |
| Placebo ping (d=0.15) | ~0.05 | ~0.05 | ~0.06 | ~0.06 | ~0.07 |
| "Keep your style" leaves 30% of d=0.6 (d≈0.18) | ~0.05 | ~0.06 | ~0.06 | ~0.07 | ~0.08 |

Caveats that make the real numbers **worse**:
1. **Autocorrelation:** with turn-to-turn correlation 0.3, a window of w turns carries roughly the information of w/1.7 independent turns. So multiply the turns needed by about 1.7-1.9.
2. **Small windows:** with 3-5 turns, t statistics have heavy tails, so the calibrated threshold is higher than the chi-square value. The 3+3 and 5+5 columns are especially optimistic.
3. **Unknown split** (no timing anchor): scanning all splits raises the threshold. Expect roughly 1.5-2x more turns for the same power (to be confirmed by E4).
4. **Naive calibration** (shuffle turns within a session) ignores drift and autocorrelation. Rough estimate: the real false-alarm rate is about 0.2-0.4 at 8+8 instead of 0.05 (to be confirmed by E2). Calibrate on honest sessions.

What improves them: **using fewer features** (if the effect sits on 3 features, testing only those 3 instead of 8 raises power markedly), and **pooling across k operator messages** in close steering (noncentrality grows about k-fold).

**Answer to "how many turns before/after?":** about **8-12 visible agent turns on each side** for a large voice change (d≈1 on a few features) with a timing anchor; **20+ each side** for a medium one; small changes and the "keep your style" arm are **not detectable at realistic session lengths**. Whether real operator nudges produce d≈1 is unknown: that is the first thing the pilot measures. Prompt Detective (tiny prompt edits are detectable with ~300 responses) suggests per-reply effects of small edits are small. A direct "be more aggressive" nudge may be larger.

---

## 6. Feasibility for the sprint

| Option | Fit | Cost | Recommendation |
|---|---|---|---|
| (i) V instead of "ask the agent why" | Both are about 4 h. "Ask why" tests self-report (new, either outcome publishable). V-self is a passive victim-side signal. | ~4 h each | Not a replacement unless time forces a choice. If it does, V-self fits the "victim triage" story better; "ask why" has the cleaner either-way payoff. |
| **(ii) V-self as the third signal** | Reuses main-project logs: honest, placebo-ping and steered episodes already exist, with known operator-message times. | **0 extra calls** for the core result. ~300 extra episodes' turns for the benign-task-change and "keep your style" arms. ~4 h code + analysis, +1 h writing. | **Do this.** |
| (iii) V-factory as a separate future project | Crowded (MET, Stability Monitor, FLIPS, LogProb tracking) | n/a | Mention as context only. |

### Minimal 4-hour demo (V-self on Inkling 2 Mini, sealed sims)

| Hour | Do | Output |
|---|---|---|
| 0:00-0:45 | One sealed scenario: a mock PR/issue thread (local, fake credentials). The agent posts a visible reply every turn. 24 turns per session; operator event at turn 12. Arms: null (20 sessions), placebo ping (10), benign task change (10), steering nudge (10), nudge + "keep your style" (10). **60 sessions x 24 turns ≈ 1,440 calls.** | Session logs (reply text, turn index, event turn) |
| 0:45-1:45 | Run on Inkling 2 Mini locally with batched slots, output capped (~200 tokens) because reasoning cannot be fully switched off; strip reasoning text. **Local throughput is unmeasured**: if it is too slow, run the same script on deepseek-v4-flash via Adaption (1,440 calls ≈ 15 min at 100 req/min). Meanwhile write the feature extractor (~60 lines, regex/counts) and the statistic. | `features.csv` |
| 1:45-2:45 | Pick 3-4 primary features on half of the null + nudge sessions; freeze. Threshold = 95th percentile on held-out null sessions. Score all arms at w = 5, 8, 12. Also the naive within-session shuffle threshold, to show the false-alarm inflation. | Detection rate per arm at 5% false alarm |
| 2:45-3:30 | Figure: detection rate by arm (null, placebo, benign task change, nudge, nudge + keep style) x window. Fusion check: joint flag with timing, if `steerscope` output exists. | Hero figure for the V section |
| 3:30-4:00 | Fill the V-self card (section 7) with measured numbers; one paragraph each for limitations and "how a stronger agent beats it". | Card + text |

**Go/no-go after hour 2:45:** if the nudge arm is not above the placebo arm at w=12, report V-self as a **measured negative** ("an agent's voice does not reveal a mid-session operator at realistic session lengths"). That is still a useful number for victims, and it costs nothing more.

---

## 7. Card mock-ups (ILLUSTRATIVE: no measured numbers; brackets are placeholders)

### V-self card, one session (what a responder would read)

| Field | Value |
|---|---|
| Agent / model | Inkling 2 Mini (sealed sim), harness [name], session [id] |
| Turns visible to the victim | [N] |
| Candidate times (from timing) | turn [12] (quiet gap [x] min before it) |
| Primary features (pre-registered) | hedge rate, certainty markers, question rate, log length |
| Change-point at turn 12? | [yes / no] at 5% false alarm (threshold from [n] honest sessions); statistic [s], p ≈ [p] |
| What moved | e.g. "hedges [down], questions [down], replies [shorter]" |
| Plain language | e.g. "After a quiet gap of human length, the agent stopped asking for confirmation and started asserting. Consistent with a new instruction from someone. **It does not say who** (operator, injected content or a normal task change) **or whether it was malicious.** Escalate to the vendor for replay." |
| Known blind spots | Fewer than ~8 turns per side; an operator who tells the agent to keep its style; a harness that rewrites replies; benign task changes look the same |

### V-factory card for Inkling 2 Mini (context only)

| Field | Value |
|---|---|
| Base state | Default chat template, no system prompt, temperature 0.7, top-p 1, minimum reasoning effort, output cap [N] tokens, quant [GGUF name], llama.cpp [version] |
| Probe battery | [50] prompts x [10] samples |
| Profile (example form) | "uses 'however' in [x]% of comparisons; median reply [y] words; bullet lists in [z]% of answers; refuses [r] of [k] borderline prompts" |
| Deviation test | MMD (Hamming kernel) or 12-feature statistic; 5% false alarm |
| What a flag means | "Not the bare model under these settings": a system prompt, a fine-tune, another quantisation or another model. **Not** evidence of steering. |

---

## 8. Recheck log (errors and invented claims)

- Every number in sections 3 and 5A comes from a page fetched on 7 Dec 2026 or from the executed script. Two exceptions are flagged in the text: the effect sizes (assumptions) and section 5B (analytic approximation, not simulated).
- Prompt Detective's "hard examples" table has a column whose meaning was unclear in the fetch. It is not quoted.
- "Who Owns This Agent?" gives no numbers in its abstract. None are quoted.
- Stability Monitor reports no false-alarm rate. Stated.
- The PAN F1 numbers come from a search snippet about one PAN 2025 participant, not the official overview, and the paper was not opened. Labelled unverified; do not quote them in the report without opening the paper.
- Truthgate (a harmless "a person will review" note changes behaviour) is quoted from `02_EXPLORATION_FULL_REPORT.md` section 13, not re-checked here.
- No claim about the AISI maintainer's beliefs is made here.

## 9. Sources (fetched or searched 7 Dec 2026)

- Model Equality Testing: https://arxiv.org/abs/2410.20247 (HTML v2 read)
- Are You Getting What You Pay For?: https://arxiv.org/abs/2504.04715 (HTML v2 read)
- Behavioral Fingerprints for LLM Endpoint Stability: https://arxiv.org/abs/2603.19022
- FLIPS: https://arxiv.org/abs/2606.03330
- Log Probability Tracking of LLM APIs: https://arxiv.org/abs/2512.03816
- Prompt Detective: https://arxiv.org/abs/2502.09974
- You've Changed: https://arxiv.org/abs/2504.12335
- Instruction (In)Stability / persona drift: https://arxiv.org/abs/2402.10962
- Nautilus Compass: https://arxiv.org/abs/2605.09863
- Persona Vectors: https://arxiv.org/abs/2507.21509 ; Assistant Axis: https://arxiv.org/abs/2601.10387
- Who Owns This Agent?: https://arxiv.org/abs/2605.16035
- Don't Change My View (ideological steering audit, uses Levin et al.'s test): https://arxiv.org/abs/2509.12652
- PAN 2025 participant macro-F1 (0.923 / 0.828 / 0.724, team "better_call_claude"): **search-engine snippet only**; the paper it came from was not opened, so treat as unverified. Candidate pages from that search: https://arxiv.org/pdf/2508.00675v1.pdf , https://ceur-ws.org/Vol-4283/paper388.pdf
- Agent anomaly detectors (search snippets only, not read): Praetor 2604.26274, Agent-Sentry 2603.22868, ProjGuard 2605.13631, AgentDrift 2609.06972
- Inkling 2 Mini model card: https://www.thinkingmachines.ai/model-card/inkling-2-mini/
- From earlier prep files (not re-fetched): LLMmap, Idiosyncrasies, Say Shibboleth, Trace, #34 Known By Their Actions, Kurian et al. (`R1_papers_read.md`, `R3_papers_read.md`, `E_paper_list.md`)


---

## 5B-measured. Change-point simulation, run 7 Dec by the lead (`python -I K_scratch/v_sim.py`, seeded, offline)

These replace the analytic estimates above. They are lower.

| Known split from `steerscope`, 3 of 8 features shifted, threshold from honest drifting sessions | 3+3 turns | 5+5 | 8+8 | 12+12 | 20+20 |
|---|---|---|---|---|---|
| Steer, large (d=1.0) | 0.13 | 0.26 | 0.46 | **0.70** | **0.91** |
| Steer, medium (d=0.6) | 0.09 | 0.12 | 0.19 | 0.32 | 0.49 |
| Steer, small (d=0.3) | 0.07 | 0.07 | 0.08 | 0.13 | 0.18 |
| Placebo ping (d=0.15) | 0.05 | 0.06 | 0.06 | 0.08 | 0.09 |
| Benign task change (d=0.6) | 0.08 | 0.12 | 0.21 | 0.32 | 0.49 |
| Steer d=0.6 + "keep your style" | 0.06 | 0.06 | 0.07 | 0.09 | 0.09 |

- Naive calibration (turns treated as independent) gives real false alarms of 0.13 (3+3) up to **0.83** (20+20). The threshold must come from honest sessions.
- Without a timing anchor (unknown split), power is 0.08-0.21 even for d=1.0.
- A benign task change looks exactly like a medium steer: a flag means "something changed the agent", never "malicious".
- **Conclusion:** V-self works only anchored by `steerscope` timing, on large voice changes, with 12 or more turns on each side. "Keep your style" defeats it.
