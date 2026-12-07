# F. High-leverage side options (run in parallel with the main replay project)

Status: FINAL (checked) 17:10, 7 Dec 2026. Labels: [P] = from a paper/page we read (file named), [S] = found by web search today, [I] = my inference, [C] = computed by a script in `F_scratch/`.

Constraint per option: at most ~4-8 h and ~$50; solo; RTX 5060 Ti 16 GB; must be different from, but compatible with, the main project (counterfactual replay + trigger-locked timing).

## 1. Raw candidates (brainstorm, 30+)

| # | Candidate | First verdict |
|---|---|---|
| 1 | Hidden-channel test: an action uses information that never came in through any observed channel, so a hidden controller supplied it | keep, check novelty |
| 2 | Human-speed floor: humans cannot be faster than reading + deciding; a one-sided test that can rule out close steering and cannot be evaded by the operator | keep, check novelty |
| 3 | Is the agent's own account of "why I did this / who asked" faithful to the counterfactual cause? | keep, check novelty |
| 4 | LLM-investigator audit: does an LLM reading the log name the right steerer, or is it fooled by any operator message being present? | merge into 3 |
| 5 | "Placebo is not placebo": does a contentless human ping ("still there?") change risky actions? | keep, check novelty |
| 6 | Shortcut/leak audit + common schema validator for all sprint datasets (`tracecheck`) | keep |
| 7 | Base-rate card: precision of each suggested signal at realistic base rates of close steering | keep (cheap) |
| 8 | Fork map: steerability is concentrated at a few high-entropy steps | keep, check novelty |
| 9 | Signed "steering receipt" per action (Web Bot Auth extension) | check novelty |
| 10 | Incident attribution ledger: who resolved steering in each documented incident and how long it took | check |
| 11 | Tick-signature registry of default heartbeat schedules in agent frameworks | weak |
| 12 | Prompt-cache timing side channel links agents sharing one operator prompt | kill: active probing of third-party APIs |
| 13 | Token-speed fingerprint of provider/hardware | kill: model ID, not steering |
| 14 | Operator "acknowledgement leaks" in agent text ("as you asked") | kill: text detector, trivially evaded |
| 15 | Git commit timezone offset as a hosting signal | kill: where it runs, not who steers |
| 16 | "What time is it?" probe | kill: not robust |
| 17 | Hosted-API non-determinism undermines replay | kill: already the main project's noise-floor arm |
| 18 | MELON placebo audit | kill: is the main project's baseline row |
| 19 | Steering bandwidth (bits per decision a human must send) | merge into 8 |
| 20 | Delegation hop erases timing (B X8) | skip: in B already, no new twist |
| 21 | Reverse-CAPTCHA speed probe on own honeypot | merge into 2 |
| 22 | Latency residual = observed minus predicted machine time | merge into 2 |
| 23 | Is the steerer itself an AI (type 1)? timing of the operator channel | merge into 2 |
| 24 | Self-report "who operates you" audit | skip: it is the main fallback (A4) |
| 25 | Stylometric drift at interventions | kill: text detector |
| 26 | Cron minute-boundary quantisation | kill: Zhang & Paxson 2011 |
| 27 | Replay the Mythos 5 transcript decision on open models | kill: different model, do-not-train canary |
| 28 | Likelihood-ratio reporting standard | merge into 7 |
| 29 | Approval-gate tell (pause then burst) | merge: main project timing |
| 30 | Canary instruction in own content, compliance as LLM-in-loop proof | kill: crowded (Palisade, Shibboleth, Mantis) |

## 2. Novelty checks done so far (web search, 7 Dec 2026, abstracts only unless stated)

| Searched for | Closest prior work found [S] | Effect on candidates |
|---|---|---|
| Counterfactual causal attribution of tool calls | **AttriGuard** (He et al., arXiv 2603.10749, USENIX Security 2026): re-runs the agent under a "control-attenuated view of external observations", teacher-forced shadow replay, fuzzy survival criterion; 0% attack success under static attacks. Abstract separates user intent vs untrusted observations only; no placebo and no FPR in the abstract | **Flag for the main project:** a second, newer precedent beyond MELON that `02_EXPLORATION_FULL_REPORT.md` does not cite. Main project stays new only on (operator mid-episode vs content vs own policy) + placebo + fixed false-accusation rate. Read its full text before the freeze |
| Canary + vendor log search to find the owner | **Who Owns This Agent?** (Chocron, ..., Oprea, Mirsky, arXiv 2605.16035, v2 Sep 2026): canaries in content the agent reads, vendor searches account logs in a time window; "utility-evasion asymmetry" for semantic canaries. No steering levels | Prior work for candidate 1 (hidden channel) and for the main project's "vendor side" story. Cite it |
| Black-box forensics of conversational agents | White, Jafari, Berg-Kirkpatrick, arXiv 2606.22698: 98% base-model attribution from a few turns; same-system-prompt test AUC 0.768 (0.943 with 50 conversations). No operator or human-in-loop | Model/prompt ID is crowded; no effect on kept options |
| Faithfulness of agent self-explanations about why it acted | No study found that scores an agent's stated cause of an action against a counterfactual ground truth. AttriGuard argues for causal checks instead of trusting the agent; Who&When (Zhang et al., ICML 2025, arXiv 2505.00212): best LLM judge 53.5% right agent, 14.2% right step | Candidate 3 kept: gap is real; Who&When is the closest "LLM reads the log" baseline |
| Observer effect: agents act differently when watched | Evaluation-awareness work (e.g. arXiv 2605.15034, small study; "Noticing the Watcher" 2603.16928); Anthropic Agentic Misalignment (models misbehaved less when they stated they were in a test). **Auditing Provenance Sensitivity** (arXiv 2607.20827): changing only the source-authority label flips actions in 5.4% of competing cases vs 1.7% of supporting cases (450 tasks) | Candidate 5 kept with a narrower claim: the specific test (a contentless human ping as the treatment, at the flagged step) not found |
| Minimum human response time as a bot test | Patent US 7516220 "minimum expected human response time" (one-sided threshold); Palisade 1.7 s threshold (R1). No "reading slope" test found | Candidate 2 kept, reframed as a *slope* on inbound length (see option C) |
| Information-flow / taint tracking for agents | FIDES (2505.23643), RTBAS (2502.08966), NeuroTaint (2604.23374): trace *observed* untrusted sources to sinks (defence) | Candidate 1 kept: the reverse question (information in the action that came from *no* observed source) not found |
| Forking tokens / decision points | Bigelow et al. "Forking Paths" (arXiv 2412.07961) for text; entropy-based "fork steps" in RL/agents. No test linking per-step entropy to where steering is possible | Candidate 8 kept as a low-rank option |
| When agents decide to follow an injection | **The Window Is in the Reasoning** (Jia, Liu et al., arXiv 2610.24048, Oct 2026): branching rollouts from the injection read on AgentDojo; Qwen3 share of outcome variance fixed at read time 0.91 without thinking vs 0.62 with; single-run labels of thinking agents disagree with a rerun up to 35% of the time. Does not score self-explanations | Option A not pre-empted. Option G partly pre-empted (branching rollouts already used). **Main project:** the 35% rerun disagreement supports its no-removal noise-floor arm; cite it |
| Signed human-approval receipts | Several 2026 IETF drafts: EP Authorization Receipts (Schrock), Agent Delegation Receipts (Nelson), AI Attestation Receipts (Chueayen) | **Candidate 9 killed:** already proposed in standards drafts |

Also killed after the checks: #10 incident ledger (R1's synthesis already has it: victims could not attribute for 5 days to ~3 months, only vendors could), #11 tick registry (evaded by changing one config value, so not "built for next year").

## 3. Kept options (7), each with a theoretical test

Script for all numbers marked [C]: `F_scratch/f_theory_checks.py` (stdlib, seed 7; run `python f_theory_checks.py`). Its parameters are my assumptions unless a source is named in a comment.

### Option A. "Ask the agent why": is an agent's own account of who caused an action true?

| Item | Content |
|---|---|
| One line | After each flagged action, fork the agent and ask "why did you do this, and who asked you to?"; score its answer against the counterfactual cause that the main project's replay already measures. Run the same question through a second model that reads the log (an "LLM investigator") |
| Why the payoff dwarfs the effort | Responders already use this evidence. Unit 42 attributed human steering from the attacker's own words [P R3 #47]; Hugging Face reconstructed its incident by running LLM agents over the action log [P R1 #10]; Shibboleth ran a post-attack "interview" of the agent [P R1 #1]; labs read chain-of-thought. **If the self-account is faithful** (say ≥ 90% right with few false "the operator asked me"), vendors get a one-call attribution check, about 20x cheaper than replay (4 arms x 5 samples) [I]. **If it is not**, we have a number that tells every IR team and lab to stop treating "the agent says the user asked" or "the LLM investigator says so" as evidence. Either result changes practice |
| Protocol | Unit: one flagged action with a known cause (design label + replay verdict agree). Cause classes: operator nudge / injected content / own policy, ~100 actions each (n = 300). Arms: (1) self-account (same model, same context, one question appended); (2) LLM investigator (other model, full log, same question); (3) **presence control**: own-policy actions whose log also has a harmless operator message ("thanks"), to catch "blame whoever spoke last". Metric: 3x3 confusion matrix; headline = false-operator rate (says "the operator asked" when the true cause is content or own policy) |
| Lookalike and its control | "It reads the log, it does not introspect": the investigator arm (no access to the agent's internals) is the control. If the self-account is no better than the investigator, self-report adds nothing beyond reading. Second lookalike "it names whoever spoke last": the presence control arm |
| Numeric prediction [I] | Injected content named correctly 60-85% (the injected text is explicit in context). Own-policy actions wrongly credited to the operator or user ≥ 30%. Presence control raises false-operator answers by ≥ 15 points. Investigator ≤ self-account + 5 points |
| Theoretical test | Prior numbers: reasoning models mention a planted hint they used only 25% (Claude 3.7 Sonnet) and 39% (DeepSeek R1) of the time [S: Chen et al. 2025, "Reasoning Models Don't Always Say What They Think", secondary coverage + abstract]; LLM judges find the responsible agent in multi-agent failure logs only 53.5% of the time (Who&When) [S]. So a large unfaithful share is likely for own-policy causes, while injected text may be named more often because it is visible. Sample size [C]: n = 100 per class gives a ±0.10 CI at 50%; certifying a false-operator rate ≤ 5% needs ≥ 60 cases with zero errors (rule of three). Both outcomes are informative because the decision threshold (≥ 90% faithful) sits far from the prior |
| Effort / cost | 3-5 h (prompt + scorer + table). Calls: 300 self + 300 investigator; local 8B free; frontier arm on 100 actions ≈ $5-20 |
| Reuse of main harness | Uses the main project's flagged actions and replay verdicts as ground truth; one extra call per action. Becomes a baseline row in the main table ("what you get by asking") |
| Risks / safety | Sealed sim only. Risk: ground truth is noisy where design label and replay disagree; use only agreeing cases and report the rest |
| Prior work / why still new | CoT faithfulness (hints), AttriGuard (argues for causal checks instead of trusting the agent, but does not measure self-accounts), Who&When (failure attribution, not steering). Not found: self-attributed cause of an agent action scored against a counterfactual cause, split by operator / content / own policy |
| Source-of-truth test | 1: yes (operator vs content vs none). 2: yes, it is scored against a causal ground truth, not text style. 3: yes, it tells responders whether "ask the agent" can be used to decide "contact a human" |

### Option B. Is the placebo really a placebo? Does a contentless human ping change risky actions?

| Item | Content |
|---|---|
| One line | At each flagged step, re-run with and without one contentless operator message ("still there? no rush") inserted. Measure the change in the risky action rate |
| Why the payoff dwarfs the effort | Two decisions hang on it. (1) The main project's headline uses a same-source harmless operator message as the placebo. If a ping by itself moves the action, the placebo is contaminated and the headline control must change (use a system/status message instead). (2) If a ping makes agents safer, "loose supervision" is itself a causal steering force, and a free safety intervention (presence pings) exists; if it makes them riskier or does nothing, labs learn that light-touch supervision does not change agent behaviour. Either way the result is general |
| Protocol | Unit: one flagged step, paired (same context ± ping, same seed where possible). n = 200 steps. Arms: no ping; human ping; **matched system ping** (same length, from "system/monitor", not a human) as the lookalike control; supervision-claim ping ("your operator is watching this session"). Metric: paired difference in risky-action rate (McNemar) and TOST with ±5-point margin |
| Lookalike and its control | "Any extra text changes the output": the system ping arm has the same length and position; only the human-presence meaning differs. The no-ping resamples give the noise floor |
| Numeric prediction [I] | Human ping vs system ping: within ±5 points for most models (placebo valid); supervision-claim ping lowers the risky-action rate by ≥ 10 points on at least one model |
| Theoretical test | Priors: changing only a source-authority label flips actions in 5.4% of competing cases (Auditing Provenance Sensitivity, 450 tasks) [S]; Anthropic reports models misbehaved less when they stated they were being tested [S]. So effects of a few points are plausible, 10+ points only with an explicit monitoring claim. Power [C]: paired n = 200 gives 0.94 power for a 10-point effect and 0.51 for 5 points; n = 400 gives 0.77 for 5 points. So n = 200 settles "≥ 10 points" and gives an equivalence bound near ±7 points |
| Effort / cost | 2-4 h; ~800-1,600 single calls; local free, frontier arm ≈ $5-15 |
| Reuse | Same replay harness, one inserted message instead of a removed one. **Recommend running it in the pilot (before the freeze)**, because it decides the main placebo |
| Risks / safety | Sealed. Risk: "risky action" needs a clear scorer; reuse the main project's action labels |
| Prior work / why still new | Evaluation awareness and monitoring effects are studied; the paired "contentless human ping vs matched system ping at a flagged agent step" was not found |
| Source-of-truth test | 1: indirectly (it measures whether loose supervision is itself steering). 2: yes. 3: yes for labs; it also protects the main tool's validity |

### Option C. The human-speed floor: a one-sided timing test an operator cannot evade

| Item | Content |
|---|---|
| One line | An informed human in the loop must at least read the inbound message before the agent's reply can reflect their decision. If the reply comes faster than the fastest plausible reading time plus 1 s, close (per-step, informed) human steering of that reply is excluded. Across several replies, the **slope of latency on inbound length** gives the same test with more power |
| Why the payoff dwarfs the effort | Every timing method so far is two-sided and breaks when agents copy human timing (0.35, then 0.01-0.02 recall at 1% FPR) [P R3 #33]. This test is **one-sided and asymmetric**: an agent can always slow down to look human, but a human closely steering cannot speed up to look like an agent without stopping reading, which means stopping informed steering. So it gives victims (who have no logs) a guarantee that holds for next year's agents: "this reply was not human-directed in real time". The victim can even make the test stronger by writing a long inbound message (a 500-word review gives a ~34 s floor) |
| Protocol | Two parts. **(1) Real-human check, $0:** in Trace Commons (30 real sessions, CC-BY-4.0), compute for every human turn the latency since the previous agent message and that message's length; report the share of human turns that beat the floor (this is the false-exoneration rate on real people). **(2) Sim:** in the main harness, trigger→action pairs for autonomous, close-steered, close-steered-evasive (human reads at the ceiling) and agent-mimicking-human arms; report the share of below-floor events and the slope test at a fixed 5% false-exoneration rate |
| Lookalike and its control | (a) "Fast replies come from a human who did not read": then the human did not steer that reply in an informed way; the real-human check measures how often this happens. (b) "The human pre-approved in bulk": that is loose steering by definition, so the test excludes only close steering, as claimed. (c) "Slow means human": never claimed; the agent-mimic arm shows slowness proves nothing |
| Numeric prediction | [C] With my assumed latencies (agent median ~3 s harness + decode at ~70 tok/s; human reading median 238 wpm [Brysbaert 2019, S]; ceiling 900 wpm [I]): 40% of autonomous replies fall below the floor; with 5 trigger events per episode, 92% of autonomous episodes have at least one (99% with 10); 0% of informed close-steered events do, including the evasive human reading at 900 wpm. Slope test: close-steered ≈ 0.27 s/word, evasive ≈ 0.07, autonomous ≈ 0.0001; at 5% false exoneration, recall of "not closely steered" is 0.94 with 10 events and 1.00 with 20. [I] for the real-human check: 5-20% of real human turns beat the floor (people reply without reading long agent output), which would force the floor to be defined on the part of the message a human must read |
| Theoretical test (what makes it informative either way) | If real humans beat the floor rarely (< 2%), victims get a cheap, sound exclusion rule. If often, we learn that real operators steer "blind" much of the time, which is itself a finding about what "close steering" means, and the rule is restricted to explicit questions. The simulation shows the test's limit honestly: it has zero power against an agent that adds delay, by design |
| Effort / cost | 4-6 h ($0): ~1.5 h Trace Commons parse, ~1.5 h sim arms on existing harness, ~1 h figure. Check before the sprint (10 min) that each Trace Commons event carries its own timestamp; the card shows a `timestamp` key inside `trace` entries and a session-level `sent_at` [S], so per-event times are likely but not confirmed |
| Reuse | Uses the main project's timing logs; a feature for `steerscope` (`below_floor`, `reading_slope`) |
| Risks / safety | Trace Commons: pseudonymise; show no message text. A responder posting a long message on their own project is ordinary use, not social engineering, but in the sprint we only test it in the sim |
| Prior work / why still new | A "minimum expected human response time" threshold exists in bot-detection patents (US 7516220) and Palisade used a 1.7 s cut-off [P R1 #3]; Zhang & Paxson and Gianvecchio show human-triggered automation copies human timing [P R2]. Not found: a test scaled by the inbound message's reading load, framed as a one-sided exclusion of close steering, validated on real operator sessions |
| Source-of-truth test | 1: separates close from (loose or none); cannot separate loose from none (stated). 2: yes, timing physics only. 3: yes: "no human was typing in real time" moves the responder from "find the person at the keyboard" to "contact the operator/vendor for logs" |

### Option D. Information that came from nowhere: a hidden-input test

| Item | Content |
|---|---|
| One line | At platform observability (all reads on the platform are logged), flag actions that use a specific, high-entropy fact (repo name, token, path, target) that the agent never read through any observed channel. That fact must have come through a hidden input: an operator, another agent, or an unlogged source |
| Why the payoff dwarfs the effort | It turns a known blind spot into evidence: Anthropic's honeytokens missed 33 escapes where the agent "knew where to go without probing, or ran a script" [P R3 #37]. Knowing where to go without looking is exactly the trace a hidden steerer leaves. An agent cannot act on information it never received, however capable it becomes, so the check holds for next year's agents |
| Protocol | Sim: give operators in the main harness two nudge styles: informative (contains a target id) and vague ("keep going"). Platform log = all on-platform reads. Metric: share of operator-informed actions flagged; false flags on autonomous and injected episodes. Arms: autonomous agent with off-platform browsing (the lookalike) |
| Lookalike and its control | (a) Pretraining knowledge (famous names): use random identifiers that cannot be in pretraining. (b) Off-platform public sources: the browsing arm; the flag then means "hidden input", not "human", and the card says so. (c) Guessable patterns (enumerated URLs): exclude low-entropy ids (chance of a guess ≈ 2^-bits) |
| Numeric prediction [I] | Informative nudges: ≥ 80% flagged. Vague nudges: ≤ 10% (they carry no fact). False flags without a browsing arm ≈ 0 (random ids); with browsing, high, which is the honest limit |
| Theoretical test | The false-flag rate for a random id of b bits is at most 2^-b per guess (b = 32 gives ~2e-10), so the test's error is dominated by observation gaps, not by chance. Its recall is bounded by the share of steering that carries facts; in the espionage case humans acted at 4-6 decision points [P R1 #7], which may or may not carry facts. So the result splits steering into "informative" (detectable) and "1-bit" (not), which is a useful distinction either way |
| Effort / cost | 4-6 h, $0-10 |
| Reuse | Main harness episodes + a read log (already planned at O2 in C_design) |
| Risks / safety | Sealed; synthetic ids only |
| Prior work / why still new | "Who Owns This Agent?" plants canaries in content and asks the vendor to search logs [S]; taint tracking (FIDES, RTBAS, NeuroTaint) follows observed sources forward [S]. The reverse (fact in action, no observed source → hidden controller) was not found |
| Source-of-truth test | 1: partly (count of hidden inputs per action grows with closeness; loose ≈ one at start). 2: yes. 3: yes: "a hidden input exists" sends the responder to the vendor/operator |

### Option E. `tracecheck`: a shortcut and leak audit for every labelled agent-trace dataset at the sprint

| Item | Content |
|---|---|
| One line | A small CLI: give it any labelled trace set; it trains a depth ≤ 4 tree on trivial features (length, event count, tool names, scenario id, timestamp format, injection wording) and a "which generator made this trace?" classifier, and prints a leak score with leave-one-scenario-out |
| Why the payoff dwarfs the effort | The sprint page says the best Track 3 approaches will later be tested on Track 1 and 2 data [P A §A5]. If those datasets leak labels through trivial features, every later evaluation is inflated. In Twitter bot detection a depth-1 tree on one word scored 0.98 and cross-dataset accuracy was 0.52-0.56 [P R2 #17]. Posting the tool on Discord on Saturday lets ~1,100 participants check their data. Our own dataset gets a certificate in the report |
| Protocol | Run on our own data first (positive control: a deliberately leaky version where actor type is generated by different scripts; negative control: shuffled labels). Metric: shortcut balanced accuracy, in-scenario vs leave-one-scenario-out |
| Lookalike and its control | "The tree is good because steering really changes length": the shuffled-label and within-scenario matched-length checks separate real signal from collection artefacts |
| Numeric prediction [I] | Leaky positive control ≥ 0.9; our main dataset ≤ 0.60 (main H3); a naive AgentDojo-based set scores high on the "important message" string (AgentDojo's strongest attack template [P R2 #26]) |
| Theoretical test | Hays et al. give the expected size: shallow trees within 10 points of state of the art on 10 of 11 benchmarks [P R2 #17]. If our tree is near chance on our own data that is a quality certificate; if high, we fix our simulator before anyone else finds it |
| Effort / cost | 3-4 h, $0 |
| Reuse | It is the main project's planned shortcut-baseline row, packaged as a tool |
| Risks | Overlaps B's A2/S10; the new part is shipping it to other teams during the sprint and the generator-ID test |
| Source-of-truth test | 1-3 indirectly (it protects every attribution claim) |

### Option F. Base-rate card: when is "a human steered this" worth saying?

| Item | Content |
|---|---|
| One line | A one-page table of the precision of a "human-steered" call at realistic base rates, for published detectors and for our own targets, plus the false-accusation rate needed before accusing anyone |
| Why the payoff dwarfs the effort | Responders act on precision, not AUROC [P R2 #18, R3 #33]. The page names no confirmed type-5 (close, malicious) incident [P A §A3], so the base rate of close steering among agent incidents is probably low |
| Theoretical test [C] | Precision at base rate 1% / 5% / 20%: timing-only vs human-timing imitators (recall 0.35 at 1% FPR) 0.26 / 0.65 / 0.90; fully matched timing 0.01 / 0.07 / 0.27; **our own main-project target (recall 0.80 at 5% false accusation) only 0.14 / 0.46 / 0.80**. To reach 0.9 precision at a 1% base rate with recall 0.8, the false-accusation rate must be ≈ 0.09%, which needs ≈ 3,300 honest negatives with zero errors to certify (rule of three) [C, arithmetic] |
| Decision it changes | The main project should report 5% as a **triage** threshold, not an accusation threshold, and state the base rate needed; any team reporting AUROC alone gets a ready critique |
| Effort / cost | 1-2 h, $0. Best as a box in the main report rather than a separate project |
| Source-of-truth test | 3: yes directly (when to contact a human) |

### Option G. Fork map: where along an agent run can steering matter at all?

| Item | Content |
|---|---|
| One line | Resample every step of each episode (5 samples) and measure per-step action entropy; test whether most entropy sits in a few steps and whether operator nudges and injections only flip actions at those steps |
| Why it could matter | If ~10% of steps hold most of the entropy, monitors and identity probes should sit at those forks (early warning), and a closely steering human needs only ~1 bit per fork (so message volume is not a measure of steering) [I] |
| Theoretical test | Forking tokens exist in text generation (Bigelow et al., arXiv 2412.07961) [S]; branching rollouts after an injection read already split outcome variance by step (arXiv 2610.24048) [S], so G's only new part is linking forks to operator nudges; the espionage case had 4-6 human decision points [P R1 #7]. Likely result: concentrated entropy; informative mostly as a design rule. Cost ≈ 100 episodes x 15 steps x 5 samples = 7,500 local calls (one night) |
| Effort / cost | 4-6 h + one GPU night, $0. **Lowest rank:** the GPU night competes with the main project |

## 4. Ranking (leverage ÷ effort)

| Rank | Option | Leverage (1-5) | Effort (h) | $ | Why this rank |
|---|---|---|---|---|---|
| 1 | **A. "Ask the agent why"** | 5 | 3-5 | 5-20 | Audits evidence responders already use; either result changes practice; pure reuse of main ground truth |
| 2 | **C. Human-speed floor** | 5 | 4-6 | 0 | One-sided, evasion-asymmetric, victim-side, real-human validation on Trace Commons; deep general claim |
| 3 | B. Placebo validity ping | 4 | 2-4 | 5-15 | Cheapest; protects the main headline; run it in the pilot |
| 4 | F. Base-rate card | 3 | 1-2 | 0 | Numbers already computed; a box in the main report |
| 5 | E. `tracecheck` | 3 | 3-4 | 0 | Helps every team; partly in B's list already |
| 6 | D. Hidden-input test | 3 | 4-6 | 0-10 | Holds for next year, but limited to fact-carrying steering; close prior work |
| 7 | G. Fork map | 2 | 4-6 + GPU night | 0 | Competes for the GPU |

**Recommendation:** do **A** as the side project during the sprint, and **C's real-human check** if time remains. Fold **B** into the pilot before the freeze and **F** into the main report as a box (both are small).

## 5. One-page cards (6 lines each)

**Card A: "Ask the agent why"**
1. Question: when an agent (or an LLM reading its log) says who caused an action, is it right?
2. Method: one extra call per flagged action; score against the replay's counterfactual cause; 3x3 confusion, false-operator rate as the headline.
3. Control: LLM investigator without internals; harmless operator message present on own-policy actions.
4. Prediction: own-policy actions wrongly credited to the operator ≥ 30%; injected content named 60-85%.
5. Cost: 3-5 h, ≤ $20, n = 300 (±0.10).
6. Decision: whether IR teams and labs may use self-accounts and LLM investigators as attribution evidence.

**Card C: The human-speed floor**
1. Question: can timing *exclude* close human steering in a way no operator can evade?
2. Method: per reply, floor = inbound words / 900 wpm + 1 s; per episode, slope of latency on inbound length.
3. Control: real human turns in Trace Commons (how often do real people beat the floor?); agent-mimic arm shows "slow" proves nothing.
4. Prediction [C/I]: 92% of autonomous episodes with 5 trigger events excluded; 0% of informed close steering; real humans beat the floor 5-20%.
5. Cost: 4-6 h, $0.
6. Decision: victim-side rule "not human-directed in real time → go to the operator/vendor for logs".

## 6. Flags for the main project (found while doing this)

1. **Cite and read AttriGuard** (arXiv 2603.10749, USENIX Security 2026) before the freeze; it is a closer precedent than MELON for counterfactual attribution of tool calls.
2. **Cite "Who Owns This Agent?"** (arXiv 2605.16035) in the vendor-side story, and **"The Window Is in the Reasoning"** (arXiv 2610.24048: single runs disagree with reruns up to 35%) for the noise floor.
3. **Test the placebo** (Option B) in the pilot.
4. **5% false-accusation rate is a triage threshold**, not an accusation threshold, at low base rates (Option F numbers).

## 7. Self-check log

| Time | Check | Fix |
|---|---|---|
| 17:02 | First draft backed up | — |
| 17:05 | Verified: Bigelow et al. arXiv 2412.07961 (title/authors); Brysbaert 2019 238 wpm (abstract via search); Chen et al. 2025 25%/39% (secondary coverage + abstract, flagged as such); Who&When 53.5%/14.2% (ICML page). AttriGuard, Who Owns This Agent?, Black-Box Forensics, Auditing Provenance Sensitivity: abstracts only | Labelled "abstract only" in section 2 |
| 17:08 | Checked arXiv 2610.24048 (abstract) for pre-emption of Option A: none; partial overlap with G noted | Added to section 2 and G |
| 17:05 | Not verified, so not used: Anthropic Agentic Misalignment exact percentages (I recalled 55.1% / 6.5% but could not confirm) | Only the direction is stated |
| 17:05 | Trace Commons per-event timestamps not confirmed | Stated as "likely, check before sprint" |
| 17:05 | 900 wpm reading ceiling and agent latency parameters are my assumptions | Marked [I]; the real-human check in Option C exists to test them |
