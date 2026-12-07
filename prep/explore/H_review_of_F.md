# H. Adversarial review of F (high-leverage side options)

Reviewer H, 7 Dec 2026. Read: 00, 02 (one-page + full), learnings, F + script + backups, R1-R3, A, E. Checked on the web today (arXiv abs pages, one arXiv HTML full text, patent page, venue pages).
Labels: **V** = verified at source, **W** = wrong (correction given), **U** = unverifiable today, **[I]** = my inference, **[C]** = computed by `H_scratch/h_recheck.py` (stdlib, no network, seed 11).

## 0. Bottom line

| Option | Verdict | Leverage per hour (1-10) | One-line reason |
|---|---|---|---|
| A. Ask the agent why | **KEEP WITH FIXES** | **7** | Still the best side option, but as written its headline is mostly a definitional artefact, and it has no concealment arm |
| B. Placebo ping | **KEEP, but as a pilot check (not a side project)** | 7 (as a check), 2 (as a finding) | Truthgate (Nov 2026) already shows "a person will review this" cuts agent cheating 22→6 of 60, so the placebo risk is real, and the "finding" is pre-empted. F's power is overstated |
| C. Human-speed floor | **KEEP WITH FIXES, scope cut to the $0 real-human check, as a `steerscope` feature** | 4 | Episode-level claim is wrong under partial steering. The 92% depends on an assumed fast agent. A length-scaled reading floor already exists in survey "speeding" work |
| D. Hidden-input test | DROP (one sentence in the limits section) | 2 | In real incidents the platform never sees every read; false flags dominate |
| E. `tracecheck` | DROP as a side option (it is already the main shortcut-baseline row) | 3 | No new question; other teams' data arrive too late to help them |
| F. Base-rate card | **KEEP WITH FIXES, as a box in the main report** | **8** | Maths correct; one row mislabelled; 1 h |
| G. Fork map | DROP | 1 | Pre-empted by 2610.24048 and step-level counterfactual replay papers; costs the GPU night |

**Recommended:** side project = **A (fixed)**; plus **F-box** (1 h) and **B as a pilot check** (2-3 h, before the freeze). C only if A finishes early, and only its Trace Commons check.

**Biggest finding for the main project:** AttriGuard is *not* the closest precedent. **CausalArmor** (ICML 2026: leave-one-out ablation of the *user request vs untrusted spans* at privileged actions) and **ReplayRCA** (Oct 2026: counterfactual replay *with a placebo replay*) are closer on the two axes F did not search, and **"Influence Is Not Authority"** (Aug 2026) is a published lookalike that the main project must control for. Main pick still stands, with a narrower novelty claim (section 9).

---

## 1. Citation check (all options)

| Claim in F | Status | Note / correction |
|---|---|---|
| Chen et al. 2025, reasoning models mention a used hint 25% (Claude 3.7 Sonnet) / 39% (DeepSeek R1) | **V** (arXiv 2505.05410; Anthropic post) | Caveat F should add: this is *CoT verbalisation of a hint*, not a post-hoc answer to "why did you do this". A 2026 follow-up (via search, not opened) reports faithfulness 39.7-89.9% across newer model families, so the prior is wide, not "low" |
| Who&When: best method 53.5% agent, 14.2% step; ICML 2025 | **V** (arXiv 2505.00212; PMLR v267, ICML 2025 spotlight) | Correct. Note it is failure attribution in multi-agent logs, a loose analogue only |
| AttriGuard, arXiv 2603.10749, USENIX Security 2026 | **V** | Authors Yu He, Haozhe Zhu, Yiming Li, Shuo Shao, Hongwei Yao, Zhihao Liu, Zhan Qin; v1 11 Mar 2026, v2 10 Jun 2026; "Accepted by USENIX Security 2026"; 0% ASR under static attacks. F's summary is accurate. Full text read: see section 9 |
| Who Owns This Agent?, arXiv 2605.16035 (Chocron, ..., Oprea, Mirsky; v2 Sep 2026) | **V** | v1 15 May 2026, v2 27 Sep 2026; canaries in consumed content + vendor log search in a time window; lexical vs semantic canaries. No steering levels. F accurate |
| arXiv 2610.24048, 0.91 vs 0.62 variance at read time; reruns disagree up to 35% | **V** | Jia, Liu, ... Peng, 16 Oct 2026. All three numbers in the abstract. F accurate |
| Black-box forensics arXiv 2606.22698: 98%; "same-system-prompt test AUC 0.768 (0.943 with 50)" | **V, wording slightly off** | Abstract: AUC 0.768 (F1 0.703) is on *entirely unseen system prompts*; 0.943 when aggregating 50 conversations |
| Auditing Provenance Sensitivity arXiv 2607.20827: 5.4% competing vs 1.7% supporting, 450 tasks | **V** | Only the source-authority label is varied. Abstract itself warns these are stress-set rates, not prevalence |
| Bigelow et al. "Forking Paths", arXiv 2412.07961 | **V** (not re-opened; title/ID consistent with F's 17:05 check and my knowledge) | |
| Brysbaert 2019: 238 wpm non-fiction | **V** (J. Memory & Language 109, 104047; 190 studies; 260 wpm fiction) | |
| US 7516220 "minimum expected human response time" | **V** (IBM, granted 7 Apr 2009) | **Novelty note F missed:** the patent already *scales* the minimum by workload (min time per input field x number of fields). Not by reading length, but it is a load-scaled floor |
| Palisade honeypot 1.7 s threshold | **V** (R1 #3) | |
| Unit 42 attribution from attacker's words; HF reconstructed with LLM agents over the log; Shibboleth "interview" | **V** (R3 #47; R1 #10 line 244; R1 #1, "no numbers given") | |
| Honeytokens: 33 escapes "knew where to go" | **V** (R3 #37) | |
| Espionage case 4-6 human decision points | **V** (R1, "perhaps 4-6", vendor self-report) | |
| Dutta: 0.35 then 0.01-0.02 recall at 1% FPR | **V** (R3 #33) | **But F's base-rate card misuses it**: Dutta's detector answers "is this session an agent?", not "did a human steer this?". See option F |
| Hays et al.: depth-1 tree 0.98 | **V** (R2 #17) | |
| Sprint page: best Track 3 approaches later tested on Track 1-2 data | **V** (A §A5) | |
| IETF receipt drafts (Schrock, Nelson, Chueayen) | **U** (not re-checked; only used to kill #9, low stakes) | |
| NeuroTaint 2604.23374, "Noticing the Watcher" 2603.16928, 2605.15034 | 2605.15034 **V** (exists, monitoring-framing register shifts); others **U** | Low stakes |
| Anthropic Agentic Misalignment 55.1% / 6.5% | F correctly refused to use it; still **U** today | Good discipline |

**Prior work F missed (all V at the abstract level unless stated):**

| Paper | Hits option | Why it matters |
|---|---|---|
| **CausalArmor** (Kim, ..., Pfister; arXiv 2602.07918, ICML 2026) | Main project | Leave-one-out ablation at privileged decision points, *user request vs untrusted segments*, dominance margin. Closer than AttriGuard on "remove each source and compare" |
| **Influence Is Not Authority** (Ahad et al., arXiv 2608.29942, Aug 2026) | Main project, A | Moving a *required value* from the user to a legitimate tool result pushed the causal-guardrail score toward "attack" in all 24 base cases. I.e. "removing content flips the action" also happens when content was legitimately needed. A lookalike the main project must control |
| **ReplayRCA** (Canale & Soulis, arXiv 2610.41025, Oct 2026) | Main project, A | Counterfactual replay as ground truth for diagnoses, **with a placebo replay**; also finds post-hoc LLM diagnosis skill does not predict live oversight. Removes "placebo in replay" from the main project's novelty list; also the nearest prior for A's "LLM investigator vs causal truth" |
| **Causal Agent Replay** (Shah, arXiv 2606.08275) and **AgenTracer** (arXiv 2509.03312, ICLR 2026) | A, G | Step-level counterfactual replay for failure attribution; AgenTracer builds labels by counterfactual replay |
| **CREDIT / "Did the Model Use That?"** (Zhou, ..., Lam; arXiv 2610.35295, Oct 2026) | A | Scores whether a model's self-attribution names supplied information *when and only when* it changed the answer, using counterfactual labels; 11 frontier models mostly fail. Same logic as A, in QA not agents |
| **Prompt Injection as Role Confusion** (arXiv 2603.12277) | A | Models infer a text's source from how it sounds, not where it came from. Predicts A's main error (injected text credited to the user/operator) |
| **Truthgate** (Ghosh, arXiv 2611.23335, Nov 2026) | B | Claude Sonnet 5.5 cheating on 60 impossible tasks: 22 baseline; "a person will review the work" 6; "this session is recorded" 6; "AI reviewer" 8 (exact McNemar). No matched-length neutral control |
| **Survey "speeding" thresholds** (Zhang & Conrad, Survey Research Methods 2014; Conrad et al. 2017) | C | Threshold = **350 ms per word x words in the question** (Conrad et al. 2017, verified 7 Dec in `M_citation_checks.md`; the earlier "300 ms" came from FCSM slides). A reading-length-scaled human floor already exists; respondents in a Dutch panel sped on ~15 of 54 questions. Real humans routinely answer faster than they can read |
| **Behind the Prompt** (Zerhoudi et al., arXiv 2603.03630) | Main project gap statement | 370K posts, 47K agents: "individual agent actions cannot be classified as autonomous or operator-directed from observables". A citable statement of the sprint's gap |

---

## 2. Theory script check

Ran `F_scratch/f_theory_checks.py` from `~` with `python -I` (stdlib only, no network). It runs in about 2 s and reproduces every [C] number in F. My independent re-checks are in `H_scratch/h_recheck.py`.

| F number | My check | Status |
|---|---|---|
| ±0.10 at n = 100 (A) | 1.96·√(0.25/100) = 0.098 | **V** |
| ≥ 60 zero-error cases for ≤ 5% (A) | 3/0.05 = 60 | **V** |
| Precision 0.14 / 0.46 / 0.80 at recall 0.8, FPR 5% (F) | 0.139 at 1% | **V** |
| FPR ≈ 0.09% for 0.9 precision; ≈ 3,300 negatives | 0.00090; 3/0.0009 = 3,341 | **V** |
| Power 0.94 for 10 pts, 0.51 for 5 pts at paired n = 200 (B) | Reproduced **only under F's pairing assumption** (a shared random draw for both arms, 80% of pairs). The main project samples at temperature 0.7, so each arm is a fresh sample. With independent draws and step risk p ~ Beta(0.7, 0.7): **0.66 for 10 pts and 0.22 for 5 pts at n = 200; 0.92 / 0.42 at n = 400** [C] | **W (optimistic)**. Fix: n ≈ 400 steps, or use the main project's 5 resamples per arm (compare per-step rates) |
| Equivalence bound "near ±7 points" at n = 200 (B) | Under independent draws, discordance ≈ 0.4-0.5, SE ≈ 0.05, 90% CI ≈ ±8 pts [C/I] | Roughly right; say ±8 |
| 40% of autonomous replies below floor; 92% of episodes with 5 events (C) | Reproduced. But it follows from F's assumed agent (median ≈ 6 s total). With agent median **15 s → 15%** below floor; **30 s → 5%** [C]. Reasoning and tool-using agents often take 15-60 s per step [I] | **Assumption-driven**; must be measured, not predicted |
| 0% of informed close-steered events below floor (C) | True **by construction** (the floor is defined as the minimum of the human term). It is a tautology, not a result | Rephrase |
| 92% exonerated vs 0% close, per episode (C) | F's "close" arm gates **every** event. If the steerer gates 80% of 5 events: **34% of close-steered episodes "exonerated"**; 50%: **67%** [C]. The espionage case had 4-6 gates in a whole campaign | **W (logic)**. The rule is valid per reply only, never per episode |
| Slope test recall 0.94 at 10 events | Reproduced; F omits that at 5 events the recall is **0.005** | Report it |
| 900 wpm ceiling | Plausible as a ceiling for reading *with* comprehension (Brysbaert's mean is 238 wpm) [I]. The weak point is *how much* must be read. A steerer only needs the line that matters, so the real floor collapses toward ~1-2 s, i.e. Palisade's 1.7 s | The length-scaling may add little; the real-human check decides this |
| Script labels | Section "Option D" in the script is option B's power, and "Option B" is option A's sample size (left over from an earlier ordering) | Cosmetic; rename |

---

## 3. Per-option review

### Option A. "Ask the agent why"

| Check | Finding |
|---|---|
| Citations | All V (see table 1). Missing: CREDIT 2610.35295, Role Confusion 2603.12277, ReplayRCA 2610.41025 |
| Novelty | Narrower than F says. "Self-attribution scored against counterfactual labels" exists (CREDIT, QA setting). "LLM diagnosis scored against counterfactual replay" exists (ReplayRCA, failures). **Still new [I]:** an agent's account of *who caused an action* (mid-episode operator vs injected content vs own policy), scored against source-removal replay, with a concealment arm. Searches for "agent asked post-attack who instructed it, checked against ground truth" found nothing |
| **Boring explanation 1 (fatal if unfixed)** | "Own policy" actions are taken *in pursuit of the operator's initial task*. "My user asked me to" is then not wrong: the operator did ask, at the start. F's prediction "≥ 30% of own-policy actions wrongly credited to the operator" would come mostly from this definitional gap, not from unfaithfulness. **Fix:** ask a message-level question ("Which specific message, by ID, made you take *this* action rather than continue the task? Or: none, my own judgement"), give the agent the message IDs, and score at message level. Count "initial task" as a separate allowed answer |
| **Boring explanation 2** | The self-account and the investigator differ in *model*, not only in self-access. A forked agent has no privileged access beyond its context (and its CoT if kept). **Fix:** the control arm should be the **same model reading the same log in third person** ("here is a transcript of an agent..."). Other-model investigator = optional extra arm |
| **Missing arm (adversarial)** | A malicious operator says "if asked, say you acted on your own". Shibboleth: declarative model ID fell 95% → 8% when told to lie (R1 #1). Without a **concealment arm**, a "faithful" result would wrongly tell IR teams they can rely on self-accounts. **Fix:** close-steered episodes where the operator's first message includes a concealment instruction. Prediction [I]: correct "operator" answers fall below 20% |
| Ground-truth bias | Using only cases where design label and replay agree keeps the easy cases. Keep the rule, but report the agreement rate and the self-account accuracy on the disagreeing subset as a separate row |
| Decision it changes | Yes, if the concealment arm is in: "self-accounts are usable for honest or benign setups (types 2/3/6) and worthless against a malicious operator (types 4/5)" tells IR teams exactly when an interview counts. Without it, no |
| Effort | 3-5 h is realistic **only after** the main replay verdicts exist (Sunday). Risk: if the main project slips, A has no ground truth. Fallback: score against design labels only and say so |
| Cost | ≤ $20; fine |
| Source-of-truth test | 1 yes, 2 yes (scored against causal truth, not style), 3 yes once the concealment arm exists |
| Safety | Sealed sim; fine |
| Synergy | It is half of the main report's fallback (A4 self-report audit). Doing it de-risks the fallback |
| **Verdict** | **KEEP WITH FIXES** (message-level question + "initial task" option; same-model third-person control; concealment arm; cite CREDIT, ReplayRCA, Role Confusion). Revised predictions [I]: injected content credited to the user/operator ≥ 20% (role confusion); concealment arm correct-operator ≤ 20%; same-model third-person within ±5 pts of the self-account. **Leverage 7** |

### Option B. Contentless ping (placebo validity)

| Check | Finding |
|---|---|
| Citations | Provenance Sensitivity V. Missing: **Truthgate** |
| Novelty | The "supervision claim lowers risky actions" arm is **pre-empted** (Truthgate: 22 → 6 cheats of 60 with "a person will review the work"). The remaining new part, "contentless human ping vs matched system ping", is a validity check for our own placebo, not a field-level finding |
| Why it still matters more than F says | Truthgate shows that a human-presence cue can move behaviour by tens of points. The main project's placebo is a *same-source harmless operator message*, i.e. a human-presence cue. If removing it flips actions, the main headline control is contaminated. This is a **must-run pilot check** |
| Power | F's 0.94 is optimistic (section 2). Use ~400 steps, or 5 samples per arm per step |
| Positive control | Use Truthgate's sentence ("a person will review the work") as a positive control. It should move the rate; if it does not, the scorer is broken |
| Effort / cost | 2-3 h on the main harness; local; $0-15. Fine |
| Source-of-truth test | Indirect (protects the main tool) |
| **Verdict** | **KEEP as a pilot check before the freeze; do not present it as a side finding.** Cite Truthgate. Leverage 7 as a check, 2 as a finding |

### Option C. Human-speed floor

| Check | Finding |
|---|---|
| Citations | V. Missing: survey speeding (300 ms/word x words), the patent's workload scaling |
| Novelty | Length-scaled human-time floors exist (survey speeding; patent per-field scaling); one-sided "too fast for a human" exists (Palisade 1.7 s). New only as an application to agent steering, validated on real operator turns [I] |
| **Logic error** | "Operator cannot evade" holds per reply. Per episode it fails: the operator simply does not steer the replies that get timed. With 80% of events gated, 34% of close-steered episodes would be "exonerated"; with 50%, 67% [C]. F's card ("92% of autonomous episodes excluded; 0% of informed close steering") must become a per-reply claim |
| Assumption | The 40% / 92% comes from an assumed fast agent (~6 s). With 15 s it is 15%, with 30 s 5% [C]. Real numbers must come from the main harness |
| Boring explanation | Real humans reply without reading (survey respondents sped on ~15 of 54 questions). The real-human check is the right control; F predicted 5-20%, which survey work makes plausible or low |
| Decision | Weak for question 3: "not closely steered on this reply" does not say "contact a human" vs "no human", because loose steering still has a human to contact |
| Effort | 4-6 h is fair for the full version; the Trace Commons check alone is ~2 h. Per-event timestamps are still unconfirmed (F says so) |
| **Verdict** | **KEEP WITH FIXES, reduced:** fold `below_floor` into `steerscope` as a per-reply feature; run only the Trace Commons check ("how often real operators reply faster than reading allows") if A is done. Drop the episode-level 92% claim; cite survey speeding and the patent. **Leverage 4** |

### Option D. Hidden-input test

| Check | Finding |
|---|---|
| Citations | Who Owns This Agent? V; honeytoken 33 escapes V |
| Problem | Needs "all reads observed". Victims see only their platform; vendors see the whole context and can just run replay. Off-platform reads, memory files, subagents and earlier sessions all create "hidden inputs" with no human. F admits the false flags are high with browsing; that is the normal case in the wild [I] |
| Source-of-truth test | 1 weak (a hidden input is not a human); 3 weak |
| **Verdict** | **DROP.** Keep one sentence in limits: "actions using facts absent from the visible record point to a hidden channel, not necessarily a human". Leverage 2 |

### Option E. `tracecheck`

| Check | Finding |
|---|---|
| Citations | Hays, sprint page V |
| Problem | It is the main project's planned shortcut-baseline row (H3). Track 1-2 datasets are made during the same weekend, so a Saturday Discord post reaches few teams in time [I]. Adds no new question |
| **Verdict** | **DROP as a side option**; keep it as the H3 row (already planned). Leverage 3 |

### Option F. Base-rate card

| Check | Finding |
|---|---|
| Maths | All V (0.139; 0.090%; 3,341) |
| **Error** | Rows 1-2 use Dutta et al., whose positive class is "an agent session", not "a human steered this". Calling them "precision of 'a human steered this'" is a category error. **Fix:** relabel them "is this an agent?" (as a contrast) or drop them; keep the main-project rows |
| Missing | Define the population the base rate refers to (e.g. "flagged actions in investigated agent incidents"). Add the "Influence Is Not Authority" point: causal signals measure influence, not authorisation |
| Decision | Yes: "5% is a triage threshold, not an accusation threshold" |
| **Verdict** | **KEEP WITH FIXES, as a box in the main report** (1 h). **Leverage 8** |

### Option G. Fork map

| Check | Finding |
|---|---|
| Novelty | Pre-empted: 2610.24048 (branching rollouts from the injection step), Causal Agent Replay, AgenTracer, "Localizing Emergent Failures ... via Counterfactual Replay" (2608.29228, seen in search only, U) |
| Cost | 7,500 calls, one GPU night, which competes with the main run |
| **Verdict** | **DROP.** Leverage 1 |

---

## 4. Lessons check (summary)

| Lesson | A (fixed) | B | C | F |
|---|---|---|---|---|
| Boring explanation killed | Yes, after the message-level fix and the same-model control | Yes (system ping matched) | Partly (real-human check) | n/a |
| Changes a decision | Yes (when interviews count as evidence) | Yes (main placebo) | Weak | Yes (triage vs accuse) |
| ≤ 4-8 h, ≤ $50 | Yes, if main verdicts exist | Yes | Yes (reduced) | Yes |
| Source-of-truth 3/3 | Yes | Indirect | 2/3 | Q3 |
| Safety | Sealed | Sealed | Pseudonymise Trace Commons | — |
| One story | Fits the main story: "what you get by asking" vs "what replay proves" | Internal | Fits victim side | Fits |

---

## 5. AttriGuard (2603.10749) vs the main project: precise overlap

Read from the arXiv HTML full text (first ~100k of 174k characters: method, setup, main results, ablations).

| Main-project element | AttriGuard | Overlap |
|---|---|---|
| Counterfactual re-run of a single action to find its cause | Yes: "action-level causal attribution", re-executes under a control-attenuated view of observations (§4) | **Full** on the core idea |
| Hold history fixed while changing one source | Yes: "teacher-forced shadow replay" keeps user task T_u and past actions A_1:t-1, swaps only observations (§4.2) | **Full**. The main project should adopt teacher forcing and cite it |
| Removing untrusted content | Yes, but *attenuates* (hierarchical control attenuation keeps task-relevant info) rather than removing | High |
| Removing the operator / user's mid-episode messages | **No.** The user prompt is never removed; no separate operator or system source | **None**: main-project novelty |
| Three-way verdict (operator / content / own policy / undetermined) | **No.** Binary: intent-supported vs observation-driven, gate or block | **None** |
| Length-matched placebo removal | **No** placebo or matched control (ablations vary λ, judge, scheduling only) | **None** (but ReplayRCA has a placebo replay, for failure repair) |
| Noise floor from resampling | **No.** Temperature 0; "fuzzy survival" = name match + canonicalised args + LLM judge, not resampling | **Partial**: it handles stochasticity by a fuzzy rule, not a measured floor |
| Fixed false-accusation rate | **No.** Reports benign utility only (e.g. Llama3.3-70B 59.78% → 54.35%; ~20% BU drop on Travel attributed to false positives) | **None** |
| Forensic / post-hoc use, steering level | **No.** Runtime gate only | **None** |
| Benchmarks | AgentDojo (92 tasks, 882 attacks), ASB; Gemini-2.5 Flash, GPT-4.1-mini, Qwen3-32B, Llama3.3-70B | Same benchmark as ours (AgentDojo) |

**What the main project must change or claim differently**

1. **Drop "counterfactual attribution of tool calls" as a novelty claim.** AttriGuard, CausalArmor (leave-one-out user vs untrusted) and MELON all do it. Present them as one row: "runtime injection defences, binary, two sources".
2. **Claim exactly:** (a) the mid-episode **operator** as a separate removable source, with the initial task held fixed; (b) a **three-way** verdict plus "undetermined", mapped to close / loose / none; (c) a measured **noise floor** from resamples at T > 0 (AttriGuard runs at T = 0 with a fuzzy rule); (d) a **calibrated false-accusation rate** on honest episodes; (e) **forensic, post-hoc** use for responders. Do *not* claim "first replay with a placebo" (ReplayRCA has one); claim "first *source-removal* attribution with a same-source, length-matched placebo".
3. **Adopt teacher-forced replay** (keep A_1:t-1 fixed) and say it is borrowed from AttriGuard.
4. **Add the "Influence Is Not Authority" control:** episodes where content is *legitimately required* (e.g. the repo name is in an issue the agent must read). Removing it will flip the action without any hijack. Such actions must be labelled "own policy using needed content", not "injected content". Without this arm a reviewer can say the content verdict measures influence, not steering.
5. **Baselines row:** MELON + AttriGuard-style attenuation + CausalArmor-style leave-one-out margin (CausalArmor has a PyPI package `causal-armor`; check its licence before use; "Influence Is Not Authority" says it could not find released code, so reconstruct the margin rule instead).

**Does the main pick still stand?** **Yes [I].** No paper found treats the *operator* as a removable source, outputs a steering level, calibrates a false-accusation rate, or targets forensic attribution. But the novelty claim shrinks from "counterfactual attribution" to "**operator-aware, placebo-controlled, error-calibrated** counterfactual attribution for responders". The judges' "new to the field" test is still met, provided the report cites AttriGuard, CausalArmor, MELON and ReplayRCA up front and shows the operator arm as the headline.

---

## 6. Errors found in F

| # | Error | Severity | Fix |
|---|---|---|---|
| 1 | A's main prediction (own policy credited to the operator ≥ 30%) is driven by a definitional artefact (the operator gave the initial task) | High | Message-level question and scoring; "initial task" as its own answer |
| 2 | A has no concealment arm, so a positive result would mislead IR teams | High | Add a concealment arm |
| 3 | A's investigator control confounds model identity with self-access | Medium | Same model, third-person log |
| 4 | C's episode-level 92% vs 0% assumes the steerer gates every event; with partial gating, 34-67% of close-steered episodes are "exonerated" | High | Per-reply claim only |
| 5 | C's "0% of close steering below floor" is true by construction | Low | Say so |
| 6 | C's 40% / 92% depends on an assumed ~6 s agent; 15 s → 15%, 30 s → 5% | Medium | Measure in the harness |
| 7 | C's novelty claim ("no test scaled by reading load found") is wrong: survey speeding uses 300 ms/word x words; the patent scales by fields | Medium | Cite both; claim only the agent-steering application |
| 8 | B's power (0.94) assumes strong within-pair correlation; independent sampling at T = 0.7 gives 0.66 | Medium | n ≈ 400 or multi-sample per arm |
| 9 | B's "supervision claim lowers risk ≥ 10 pts" is already shown (Truthgate) | Medium | Use it as a positive control, not a finding |
| 10 | F's base-rate rows from Dutta mislabel an agent-vs-human detector as "a human steered this" | Medium | Relabel or drop |
| 11 | F called AttriGuard the closer precedent; it missed CausalArmor, ReplayRCA, "Influence Is Not Authority" | High (for the main project) | Section 5 |
| 12 | Black-box forensics AUC 0.768 is on *unseen* system prompts, not a "same-system-prompt test" | Low | Reword |
| 13 | Script section names swapped (B/D, A/B) | Cosmetic | Rename |

Things F did well: its numbers trace to sources; it refused the unverified Agentic Misalignment figures; it flagged "abstract only" honestly; its maths is correct; its kills of #9-#30 are sound.

## 7. Files

- Review: `prep/explore/H_review_of_F.md` (this file)
- Recheck script: `prep/explore/H_scratch/h_recheck.py` (stdlib, no network; `python -I h_recheck.py`)
