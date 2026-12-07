# F. High-leverage side options (run in parallel with the main replay project)

Status: DRAFT 17:00, 7 Dec 2026. Being filled in. Labels: [P] = from a paper/page we read (file named), [S] = found by web search today, [I] = my inference, [C] = computed by a script in `F_scratch/`.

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
| Signed human-approval receipts | Several 2026 IETF drafts: EP Authorization Receipts (Schrock), Agent Delegation Receipts (Nelson), AI Attestation Receipts (Chueayen) | **Candidate 9 killed:** already proposed in standards drafts |

(Kept options follow below; being written.)
