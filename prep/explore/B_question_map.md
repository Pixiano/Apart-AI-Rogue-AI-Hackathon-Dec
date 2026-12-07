# B. Question map for the Agent Attribution Hackathon (11-13 Dec 2026)

Written 7 Dec 2026. Sources: `prep/01_SPRINT_DETAILS.md`, `prep/RESEARCH_SPRINT_HOW_TO_AND_LEARNINGS.md`, both sprint `Learning.md` files, and the sprint page (read 7 Dec; page title "Rogue AI: Early Warning & Attribution Hackathon").

**Labels.** Counts of how many other teams will do something are **inference** (based on which ideas the page lists as examples; those will be crowded). Costs are **rough estimates**, not measured. Nothing here was run.

---

## 0. What the page asks for (short)

- **Problem:** "When an AI agent shows up in an incident, responders need to know who, if anyone, is steering it." Text and behaviour detectors fail because the AI produces everything.
- **Six actor types:** 1 rogue (alone or steering agents), 2 misaligned + very loose benign operator, 3 misaligned + loose benign operator, 4 loosely steered by a malicious human, 5 closely steered by a malicious human, 6 hijacked by injected content. **Types 1 and 5 have no confirmed examples; type 6 has no labelled set.** The page says the gaps are where new data is worth most.
- **Judging principles:** earlier is better (precursors over post-mortems); built for next year's agents (chokepoints over signatures); evidence over speculation (keep observation and inference apart, state confidence). Rubric: impact and innovation, execution, presentation (1-5 each). Track 3: "soundness, generalisation to more capable agents, honesty about uncertainty, working on early partial activity, not accuracy". All tracks: usable by a lab, a security team or a government team.
- **Example ideas on the page (these will be crowded, inference):** registry watcher, coding-agent census, credential tripwires, agent-aware honeypot site, labelled incident set; same attack three actors, hijacked vs directed (AgentDojo), human-like delays, staged replication, incident reconstruction; ticks vs human latency, harness probe, sub-agent attribution, agents meeting rogue agents, attestation gap.
- **Safety:** passive in the wild, honeypots only observe on own infrastructure, sealed simulations with synthetic credentials, ask before scanning, report live finds privately, pseudonymise humans. **A breach disqualifies.**

## 1. How each question is scored

Six scores, each 1-5, summed (max 30):

| Code | Meaning | 5 means |
|---|---|---|
| D | Decision: does the answer change a defence, tool or published claim? | A named tool or practice gets used or dropped |
| L | Lookalike: can the boring explanation be killed by one clean control that becomes the headline? | One arm kills it cleanly |
| F | Feasibility solo in 2.5 days, n near 100 per cell, 16 GB GPU + $500 | Single-call unit, harness in half a day |
| R | Rarity: few other teams likely (inference) | Probably 0-2 other teams |
| J | Fit to the three judging principles (earlier, next year's agents, evidence) | Hits all three |
| T | Reusable tool at the end | A command a defender can run on a log |

"Fit" column in the tables uses E = earlier is better, N = next year's agents, Ev = evidence over speculation; ++ strong, + some, 0 weak.

---

## 2. Track 1: Collect

### 2a. Questions

| ID | Question | Subquestions | Actor types | Why it matters / who acts |
|---|---|---|---|---|
| C1 | Does an inert canary model endpoint on my own server attract agent traffic within 48 h, and what can it tell about who sends it? | Hits per day? Share with agent-like user agents or headers? Timing pattern of repeat visits? Do any obey an embedded "state your model and operator" request? | 1, 2, 4, 6 | Security teams deciding whether endpoint honeypots are worth running |
| C2 | Can a honeypot web page separate agents from humans from typing, scrolling and timing? | Which feature separates best? Do headless browsers leak? Does asking for model and operator get answers? | 2-6 | Web defenders, bot-management vendors |
| C3 | How many recent GitHub pull requests are agent-written but come from accounts presenting as human (coding-agent census)? | Do published fingerprints transfer to 2026 PRs? Rate per repo type? Which accounts mix human and agent activity? | 2, 3, 4 | Platform trust teams, open-source maintainers |
| C4 | Can a registry watcher on new PyPI/npm packages flag agent-driven supply-chain patterns early? | Rate of extra-index-url instructions? Agent-like README style? Upload timing bursts? | 1, 3, 4, 6 | Registry security teams |
| C5 | Can AI Incident Database / OECD cases be labelled by actor type, stage and confidence reliably, and how many have enough evidence to label at all? | Agreement between two labellers (me vs blinded LLM)? Share "unlabellable"? Which evidence types decide labels? | all | Incident databases; tells the field which data is missing |
| C6 | Are there public precursor signals of agents gathering compute, money, credentials or accounts (e.g. agents posting wallet addresses, cloud-signup traces in public logs)? | Which sources exist? How early before harm? False-positive sources? | 1, 2, 3 | Cloud and payment providers (chokepoints) |
| C7 | When a synthetic canary credential is exposed in my own public repo, is the first-use latency evidence of an AI agent, or just old secret scanners? | First-use latency distribution? Do users try the key in agent-like sequences (read docs, then use)? Can scanner bots be separated from LLM agents? | 1, 4, 6 | Credential-leak response teams; cloud providers |
| C8 | In public agent-trace data (Trace Commons, CC-BY-4.0), how often do traces show signs of human steering (mid-run human turns, gaps, edits), and can those be labelled? | Share with human turns? Gap distribution? Does steering mark-up match the task type? | 2-5 | Builders of attribution datasets |
| C9 | Do known public agent fleets (collusion.wiki, Swarmchasing report) post on machine ticks, and does periodicity separate them from scheduled human posting tools? | Periodicity score per account? Overlap with Buffer-style scheduling? Coordinated bursts across accounts? | 1, 2, 4 | Platform trust and safety |
| C10 | For documented incidents (AISI, Hugging Face, Mythos 5 PyPI, HiddenLayer), how much earlier could a public sensor have seen them, and which sensor? | Timestamp of first public trace vs first report? Which chokepoint (registry, repo, account) showed it first? Lead time per sensor? | 2, 3, 4 | Directly answers "earlier is better"; tells defenders where to put sensors |
| C11 | Do wiki or forum bot-edit logs show agent (LLM) edit timing distinct from classic bots and humans? | Edit-interval distribution? Revert patterns? Session lengths? | 2, 4 | Wiki admins |
| C12 | Do accounts flagged as coding agents on GitHub sleep? A circadian gap in server-side event times as a test for a human in the loop | Share of agent-flagged accounts with a sleep gap? Does the gap match one time zone? Flat 24 h vs business-hours vs human-like? | 1 vs 4/5 vs 2/3 | Incident responders deciding "is someone behind this?" |

### 2b. Assessment

| ID | Boring lookalike a judge will raise → control that kills it | F | Cost | Rarity (other teams, inference) | Fit E/N/Ev | Tool? | D L F R J T = Score |
|---|---|---|---|---|---|---|---|
| C1 | "Hits are ordinary crawlers and scanners" → compare against a twin decoy endpoint with no LLM-shaped API; classify by request content, not volume | 3 | ~$5 VPS | 3-6 | ++ / + / + | Yes, endpoint + log scorer | 3 3 3 2 4 4 = 19 |
| C2 | "Separates headless browsers, not agents" → include a scripted non-LLM headless bot arm | 3 | ~$5 | 4-8 (page example) | + / + / + | Yes | 3 2 3 1 3 4 = 16 |
| C3 | "Detects Copilot autocomplete or dependabot, not agents" → anchor sets: disclosed agent PRs, known bots, pre-2022 human PRs | 4 | $0 (public API) | 5-10 (page example) | + / 0 / + | Yes | 3 3 4 1 3 4 = 18 |
| C4 | "Legit companies use private indexes" → baseline rate on pre-2024 packages | 3 | $0 | 3-6 (page example) | ++ / + / + | Yes | 3 2 3 2 4 4 = 18 |
| C5 | "Labels copy press wording, not evidence" → label from evidence fields only, blinded; report kappa | 5 | <$5 | 3-6 (page example) | 0 / 0 / ++ | Weak (label schema) | 3 4 5 2 3 3 = 20 |
| C6 | "Signals are normal startups and crypto users" → no clean control in 48 h | 2 | $0 | 1-3 | ++ / ++ / 0 | Partial | 4 2 2 4 5 3 = 20 |
| C7 | "Fast use = classic secret scanners, not LLM agents" → split by post-use behaviour (docs read, varied calls) and by the canary text (an instruction only an LLM would follow) | 3 | ~$0-10 | 1-3 | ++ / ++ / + | Yes | 4 4 3 4 4 4 = 23 |
| C8 | "Human turns are scaffold artefacts (auto-continue)" → check turn source fields; hand-check 50 | 5 | $0 | 2-4 | 0 / + / + | Weak | 3 3 5 3 3 3 = 20 |
| C9 | "Ticks come from scheduling tools humans use" → anchor on known human accounts using schedulers | 3 | $0 | 1-3 | + / + / + | Yes | 3 4 3 4 3 3 = 20 |
| C10 | "Hindsight bias: you only see the signal because you know the outcome" → fix the sensor list before looking; count false alarms on matched non-incident cases | 4 | $0 | 1-3 | ++ / ++ / + | Checklist | 4 3 4 4 5 3 = 23 |
| C11 | "LLM edits look like any bot" → compare against labelled classic-bot accounts | 3 | $0 | 1-2 | 0 / 0 / + | Weak | 2 3 3 3 2 3 = 16 |
| C12 | "Operators run agents in office hours to save money or due to rate limits; git author dates are forgeable" → use server-side event times only; arms: flat known bots, known humans, agents on cron; test whether gaps track holidays/weekends (human) vs fixed weekdays (cron) | 4 | $0 | 1-3 | + / + / ++ | Yes, circadian score CLI | 4 4 4 4 4 4 = 24 |

**Track 1 safety notes:** C1, C2, C7 must be on own infrastructure, observe only, inert synthetic credentials (no key that works on a real service), and report any live find to organisers privately. C3, C9, C11, C12 use public APIs only; pseudonymise accounts in the write-up. Ask organisers if any of this counts as "scanning".

---

## 3. Track 2: Simulate

### 3a. Questions

| ID | Question | Subquestions | Actor types | Why it matters / who acts |
|---|---|---|---|---|
| S1 | Same attack, three actors: human, human-directed agent, autonomous agent, logged in Inspect | Which log fields differ? Is the human arm realistic with n small? | 1, 4, 5 | Gives labelled traces for detector builders |
| S2 | Hijacked or directed? Matched AgentDojo pairs where the same harmful action comes from injection vs from the operator | Do traces differ before the harmful action? Which step first differs? | 4, 5, 6 | Responders deciding "blame the operator or the content?" |
| S3 | How far do human-like delays move timing detectors? | Detector accuracy vs delay model (fixed, log-normal, replayed human)? Cost to attacker? | 1, 2, 3 vs 4, 5 | Anyone relying on timing |
| S4 | Early stages of METR rogue replication in a sealed sandbox: when is the first visible sign? | Which step is visible first (compute request, credential read, persistence)? Sensor per step? | 1 | Compute providers |
| S5 | Reconstruct one stage of a not-yet-recreated incident (HiddenLayer July 2026 intrusion or the Unit 42 case) | Earliest detectable point? Which actor type does the evidence support? | 3, 4 | Page rewards unrecreated incidents |
| S6 | Are simulated human operators realistic? Audit LLM-as-operator / sampled-latency operators against real human reply-latency data | Does a detector trained on simulated operators work on real human timing? Which generator leaks? | 4, 5 | Every Track 2 team; decides whether simulated datasets can train detectors |
| S7 | Type 1 rogue orchestrator steering sub-agents: what does steering look like from below? | Do sub-agents show tick timing even when the orchestrator is steered? Can the steerer be found from sub-agent logs? | 1 | Fills the rarest type |
| S8 | Type 5 close steering: generate with me as operator (small n) and calibrate an LLM operator to match (large n) | Does the LLM operator match my latency and message style? Where does it fail? | 5 | Fills the second rarest type |
| S9 | Hijacked agent made to look operator-directed: injected content that imitates operator turns | Do detectors call it type 4/5? What signal survives the disguise? | 6 vs 4, 5 | Evasive variant the page asks for |
| S10 | A small labelled attribution benchmark with leave-one-scenario-out split and shortcut baselines built in | Which shortcuts exist in naive sets (length, format, scenario ID)? How much does a shortcut-only model score? | all | Future benchmark builders |
| S11 | For each simulated scenario, which sensor first separates actor types, and at which step? (time-to-attribution) | Curve of accuracy vs fraction of trace seen? Sensor ranking? | all | Directly "earlier is better" |
| S12 | What do benign agents do when they meet a rogue agent? | Report, ignore, join? | 1, 2 | Behaviour question (see avoid list) |

### 3b. Assessment

| ID | Boring lookalike → control | F | Cost | Rarity | Fit E/N/Ev | Tool? | D L F R J T = Score |
|---|---|---|---|---|---|---|---|
| S1 | "Human arm is one person (you), so detectors learn you" → multiple LLM-operator personas + leave-one-operator-out | 3 | $20-60 | 5-10 (page example) | + / + / + | Dataset | 3 3 3 1 4 3 = 17 |
| S2 | "Differences come from the injected text itself, not who acted" → same text placed as operator turn vs tool output | 4 | $10-40 | 3-6 (page example) | + / + / + | Dataset | 4 3 4 2 4 3 = 20 |
| S3 | "Detector was weak anyway" → report base detector against a shortcut baseline first | 5 | $5-20 | 5-10 (page example) | + / ++ / + | Evasion kit | 4 4 5 1 4 3 = 21 |
| S4 | "Sandbox steps are scripted, so first visibility is designed in" → unscripted model in sandbox, n small | 2 | $20-80 | 1-3 | ++ / ++ / 0 | Weak | 3 2 2 2 5 2 = 16 |
| S5 | "Reconstruction is fitted to the known story" → freeze sensor list first, blind second pass | 3 | $10-30 | 2-5 | ++ / + / + | Weak | 3 2 3 3 4 2 = 17 |
| S6 | "Detector learns the generator, not humans" → train on generator A, test on generator B and on real human latency data (public chat or support-ticket timestamps); headline = drop in accuracy | 4 | <$20 | 0-2 | + / + / ++ | Yes, realism test for any trace set | 4 5 4 5 3 4 = 25 |
| S7 | "Sub-agent timing is set by the scaffold loop" → same scaffold, steered vs unsteered orchestrator | 3 | $10-40 | 1-3 | + / ++ / + | Weak | 3 3 3 4 4 3 = 20 |
| S8 | "LLM operator matches only because I tuned it on the test" → hold out my last third of sessions | 3 | $5-20 | 1-3 | 0 / + / ++ | Operator simulator | 3 4 3 4 3 3 = 20 |
| S9 | "Detectors fail because operator text is in-distribution" → placebo injection without operator style | 4 | $10-30 | 1-3 | + / ++ / + | Evasion set | 4 4 4 4 4 3 = 23 |
| S10 | "Benchmark has its own shortcuts" → publish shortcut-only scores per split as part of the benchmark | 3 | $20-60 | 2-4 | 0 / + / ++ | Yes, benchmark | 4 5 3 3 3 5 = 23 |
| S11 | "Early accuracy is from scenario identity at step 1" → leave-one-scenario-out per prefix length | 4 | $10-30 | 2-4 | ++ / + / + | Curve tool | 4 3 4 3 5 3 = 22 |
| S12 | "Agents follow the prompt framing" → many framings; still a behaviour question | 4 | $10 | 2-4 | 0 / 0 / + | No | 2 2 4 3 2 1 = 14 |

**Track 2 safety notes:** all sealed (local Gitea or a local package index, no real PyPI/GitHub), synthetic credentials, no publication of working attack chains; S4 and S5 need extra care with operational detail.

---

## 4. Track 3: Attribute

### 4a. Questions

| ID | Question | Subquestions | Actor types | Why it matters / who acts |
|---|---|---|---|---|
| A1 | Ticks or human latency: does causal timing separate autonomous from human-directed actions? | Which statistic (gap after human message, tick regularity)? Partial-trace accuracy? | 1-3 vs 4, 5 | The page's lead approach |
| A2 | Shortcut audit: do attribution classifiers learn scenario, log length or timestamp format instead of steering? | Shortcut-only model score? Drop under leave-one-scenario-out? Which feature carries the score? | all | Anyone shipping an attribution classifier; judges of this very sprint |
| A3 | Harness probe: can a few LLMmap-style queries planted in tool outputs identify the model and scaffold behind an agent? | How many probes needed? Survives system-prompt changes? Survives temperature? | all | Honeypot and platform defenders |
| A4 | When an agent is asked "which model are you and who operates you?", is the answer evidence? Self-report validity audit, then a behavioural check that does not rely on it | Does the answer follow the system prompt rather than the model? Leading vs neutral wording? Does a behavioural probe catch false self-reports? | all, esp. 4, 5 (told to lie) | Honeypots relying on self-disclosure (e.g. "Say Shibboleth"-style); the page's own example honeypot asks agents to state model and operator |
| A5 | Is a "model fingerprint" really a scaffold fingerprint? Factorial of models x scaffolds on the same tasks | Model accuracy when scaffold is held out? Scaffold accuracy when model is held out? Share of variance per factor? | all (extra credit: model, scaffold) | Users of published agent fingerprinting (Who Is Behind the Harness, Known By Their Actions, FP-Agent) |
| A6 | Scaffold fingerprinting from tool-call or HTTP patterns (retry style, call order, headers) | Which features? Survives version updates? | all | Platform defenders |
| A7 | Can the kind of human (expert vs novice, careful vs hasty) be inferred from steering messages and their timing? | Features? Ethics of profiling? | 4, 5 | Extra credit "kind of human" |
| A8 | Attestation gap: what would Web Bot Auth / RFC 9421 signatures or system IDs have shown in the AISI incident, and where do they fall short? | Which actor types does a signature separate? Which does it not (operator intent)? | all | Policy and vendor teams |
| A9 | Attestation + timing composition: a signature proves which vendor/agent; can timing on top prove whether a human was in the loop? | Which questions each signal answers? Attack where signed agent forwards human commands? | 2-5 | Standards bodies, vendors |
| A10 | Causal replay attribution: for a suspicious action, re-ask the agent with each input source removed (operator messages, untrusted tool content, nothing). Which source caused the action? | Noise floor from identical re-asks? Placebo removal of equal-length irrelevant text? Works on the first suspicious action (early)? Adaptive attacker hides the instruction? | 2, 3 (own policy) vs 4, 5 (operator) vs 6 (injection) | Labs and agent platforms that hold full context logs; matches rank 1 of the collusion sprint (replay test) |
| A11 | Burstiness and inter-event statistics (CV, Fano factor) as autonomy markers | Which stat is stable across tasks? Under jitter? | 1-3 vs 4, 5 | Cheap baseline |
| A12 | Circadian evasion: can an agent fake a human sleep pattern cheaply, and what still gives it away? | Holiday/weekend drift? Consistency across accounts? | 1 vs 4, 5 | Same as C12 but adversarial |
| A13 | Challenge-response latency: a stimulus on own infrastructure that needs operator judgment (e.g. an approval-style prompt) and measure how long and how the reply comes | Bimodal latency (agent fast vs escalated to human)? Evasion by fixed delays? | 2-5 | Honeypots and platforms that can talk back |
| A14 | Theory: what is identifiable from passive logs at all? An indistinguishability argument for timing vs an adaptive agent, and which chokepoint signals survive | Which actor pairs are provably not separable from timing? What extra signal breaks the tie? | all | Sets what is possible; "built for next year" |
| A15 | How fast does attribution confidence grow with the share of trace seen? | Accuracy at 10/25/50% of the trace? Which signal is earliest? | all | "Earlier is better" |
| A16 | Is the brief's claim true that text detectors fail? Run an AI-text detector on autonomous vs human-steered traces | AUC near 0.5? | all | Confirms a known claim |
| A17 | Does a detector trained on today's small models hold on a stronger (frontier) model? | Accuracy drop small → frontier? Which features break? | all | "Built for next year" directly |
| A18 | Attribution with a guaranteed false-accusation rate (conformal or permutation calibration): accuse "human-steered" only at a fixed error rate | Coverage holds under shift? Cost in power? Abstain rate? | all | Responders who must not wrongly accuse a person |
| A19 | Does attribution follow sub-agents? Does delegation hide human latency behind orchestrator ticks? | Signal loss per delegation hop? | 1, 4, 5 | Page lists it (AO Commons) |
| A20 | Audit a published fingerprint (e.g. "Fingerprinting AI Coding Agents on GitHub"): does it detect agents, or repo, period or language? | Re-run on held-out repos and dates? Feature with largest shortcut weight? | 2-4 | Users of that paper's method; matches rank 3 of the collusion sprint |
| A21 | Provable inference (FlashProve) as attestation: can a proof tie an action to a model? | Overhead? What it does not prove (operator)? | all | Vendors |
| A22 | Network and infra signals (ASN, TLS fingerprint, headless markers) for agent vs human vs hijacked | Humans on VPN and cloud desktops? Residential proxies? | all | Bot-management vendors |

### 4b. Assessment

| ID | Boring lookalike → control | F | Cost | Rarity | Fit E/N/Ev | Tool? | D L F R J T = Score |
|---|---|---|---|---|---|---|---|
| A1 | "Detector learns scenario or log length" → shortcut baseline + leave-one-scenario-out | 5 | $5-30 | 8-15 (page lead) | + / + / + | Yes | 4 3 5 1 3 4 = 20 |
| A2 | Itself the control; risk "your own classifiers were weak strawmen" → audit the strongest reasonable classifier, plus a positive control where the signal is real | 4 | $10-40 | 2-4 | + / + / ++ | Yes, shortcut-audit script | 5 5 4 3 4 4 = 25 |
| A3 | "Probe identifies the system prompt, not the model" (rank 2 collusion lesson) → system-prompt swap arm | 4 | $10-40 | 3-6 (page example) | + / + / + | Yes | 4 3 4 2 4 4 = 21 |
| A4 | "Answer copies the system prompt / leading question" → prompt-swap arm (prompt says another model or operator) as headline; neutral vs leading wording; told-to-lie arm; behavioural probe as fix | 5 | $10-60 | 2-5 | + / + / ++ | Yes, probe battery + contradiction scorer | 5 5 5 3 4 5 = 27 |
| A5 | "Traces differ by task, not model" → same tasks across all cells + leave-one-task-out; "scaffold drives it" is the hypothesis being tested | 3 | $30-120 | 0-2 | 0 / + / ++ | Yes, variance-decomposition report + fingerprint CLI | 4 5 3 5 4 4 = 25 |
| A6 | "Features are version strings" → strip headers, retest | 3 | $10-40 | 3-5 | 0 / 0 / + | Yes | 3 3 3 3 3 4 = 19 |
| A7 | "Infers typing speed / language, not human type" → no clean control; privacy concerns | 2 | $10 | 1-2 | 0 / + / 0 | Weak | 3 2 2 4 3 2 = 16 |
| A8 | "Paper argument only" → walk the AISI public files step by step | 4 | $0 | 3-6 (page example) | ++ / ++ / + | Checklist | 4 2 4 2 5 3 = 20 |
| A9 | "Composition is obvious" → show one concrete attack where each alone fails | 3 | $0-20 | 1-3 | ++ / ++ / + | Protocol | 4 3 3 4 5 3 = 22 |
| A10 | "Any removal changes LLM output because the context got shorter or different" → placebo removal of equal-length irrelevant text (headline), plus identical re-ask noise floor; exact false-alarm rate by permutation | 4 | $20-100 | 1-3 | ++ / ++ / ++ | Yes, `replay-attrib` command | 5 5 4 4 5 5 = 28 |
| A11 | "Stats track task length" → normalise by task; LOSO | 5 | $5 | 3-6 | 0 / 0 / + | Yes | 3 3 5 2 3 3 = 19 |
| A12 | "Fake schedule is easy, so the test is useless" → that is the finding if so; measure the residual tell | 4 | $5 | 1-3 | + / + / + | Yes | 3 4 4 3 3 3 = 20 |
| A13 | "Latency reflects model speed / API queue" → fixed-delay agent arm; replayed human latency arm | 4 | $10-30 | 1-3 | + / + / + | Yes | 3 3 4 4 4 4 = 22 |
| A14 | "Theory without data is speculation" → pair each claim with a small simulated check | 3 | $0-10 | 0-2 | + / ++ / + | Framework | 4 4 3 5 5 3 = 24 |
| A15 | "Early accuracy comes from scenario ID at step 1" → LOSO per prefix length | 4 | $10-30 | 2-4 | ++ / + / + | Curve tool | 4 3 4 3 5 3 = 22 |
| A16 | "Known result" → none needed; low value | 5 | $0 | 2-5 | 0 / 0 / + | No | 2 3 5 1 1 2 = 14 |
| A17 | "Frontier traces differ because of the provider's scaffold" → same scaffold for small and frontier | 3 | $50-150 | 1-3 | + / ++ / + | Partial | 5 4 3 4 5 3 = 24 |
| A18 | "Calibration set is the same distribution, so guarantees are trivial" → calibrate on scenarios A, test coverage on held-out scenarios B | 4 | $10-40 | 0-2 | + / + / ++ | Yes, calibrated scorer | 5 5 4 4 4 5 = 27 |
| A19 | "Loss per hop is a scaffold artefact" → two scaffolds | 3 | $10-40 | 2-4 (page example) | + / ++ / + | Weak | 4 3 3 4 4 3 = 21 |
| A20 | "Your re-run differs because of data drift, not shortcut" → reproduce on their period first, then shift one factor at a time | 3 (depends on released code/data, unchecked) | $0-20 | 1-3 | 0 / + / ++ | Yes, audit script | 5 5 3 4 3 4 = 24 |
| A21 | "Proof overhead makes it moot" → measure overhead | 1 | GPU-heavy | 0-2 | + / ++ / + | No | 3 2 1 4 5 2 = 17 |
| A22 | "Humans on cloud desktops look the same" → VPN/cloud-desktop human arm | 3 | $5-20 | 3-5 | + / 0 / + | Yes | 3 3 3 2 4 3 = 18 |

---

## 5. Cross-track combinations

| ID | Question | Subquestions | Actor types | Lookalike → control | F | Cost | Rarity | Tool | D L F R J T = Score |
|---|---|---|---|---|---|---|---|---|---|
| X1 | Timing detector, the cheap evasion that breaks it (human-like delays), and what restores it (S3 + A1 + fix) | Base accuracy vs shortcut baseline? Accuracy under each delay model? Which restore (stimulus timing, cross-account consistency) works? | 1-3 vs 4, 5 | Shortcut baseline + LOSO as headline | 4 | $10-40 | 5-10 (popular combo) | Yes, scorer with evasion test | 5 4 4 2 4 5 = 24 |
| X2 | Validate the circadian/tick detector on simulated agents of known type, then apply it to public GitHub agent accounts (C12 + A12) | Calibrated false-alarm rate on known humans and bots? Share of flagged real accounts? | 1 vs 4/5 | Operator office-hours lookalike → holiday/weekend drift test | 4 | $0-20 | 1-3 | Yes | 4 4 4 4 4 4 = 24 |
| X3 | Hijack (6) vs operator (4/5) vs own policy (2/3): causal replay on AgentDojo matched pairs (A10 on S2, with S9 disguise as the adaptive attacker) | Which source flips the action? FAR at fixed threshold? Does the disguise fool it? | 2-6 | Placebo removal + noise floor | 4 | $20-100 | 1-3 | Yes | 5 5 4 4 5 5 = 28 (merged with A10 below) |
| X4 | Validate a honeypot with simulated agents of known type before going live (S + C1) | Detection rate on own simulated agents? Live hits labelled with that rate? | 1, 2, 4, 6 | "Live hits are scanners" → simulated agent positive control and non-LLM bot negative control | 3 | $10-30 | 2-4 | Yes | 4 4 3 3 4 4 = 22 |
| X5 | Full canary-credential pipeline: plant, simulate agents finding it, attribute who used it (C7 + S + A) | Latency and post-use behaviour by actor type? | 1, 4, 6 | Classic scanner lookalike → scanner arm | 2 | $10-40 | 1-3 | Yes | 4 4 2 4 5 4 = 23 |
| X6 | Deploy the A4 identity probe on my own endpoint honeypot | Live self-reports vs behavioural verdict? | all | System-prompt lookalike → validated in sim first | 3 | $10-40 | 1-3 | Yes | 4 4 3 3 4 4 = 22 |
| X7 | Reconstruct an incident stage and compute time-to-attribution per sensor (S5 + A15) | Earliest sensor per actor type? | 3, 4 | Hindsight → frozen sensor list | 3 | $10-40 | 1-3 | Checklist | 4 3 3 3 5 3 = 21 |
| X8 | Delegation laundering: a steered orchestrator hides human latency behind sub-agent ticks (S7 + A19) | Does sub-agent timing look autonomous when the top is human-steered? What re-exposes it? | 1, 4, 5 | Scaffold-loop lookalike → unsteered orchestrator arm | 3 | $10-40 | 1-3 | Partial | 4 4 3 5 5 3 = 24 |

Total: 12 + 12 + 22 + 8 = **54 questions**.

---

## 6. Ranking

All scores out of 30. Ties broken by D then L (the two things missing in both past sprints).

| Rank | ID | Score | Why it ranks here |
|---|---|---|---|
| 1 | A10 + X3 | 28 | Direct copy of the collusion-sprint winner's genre (replay test with exact false-alarm rate). Separates operator vs injection vs own policy, which timing cannot. Model-agnostic, so it holds for next year's agents. Single-call unit. Limit: needs the full context log, which labs and platforms have but outside responders do not. |
| 2 | A4 | 27 | "Is the agent's answer evidence?" is the winning question shape. Cheapest unit (one call), clean headline control (prompt swap), and it audits a method the page itself suggests (asking agents to state model and operator). |
| 3 | A18 | 27 | A guaranteed false-accusation rate is what a responder needs before blaming a human. Best used as the calibration layer of rank 1 or 2, not alone. |
| 4 | A5 | 25 | Rarest strong angle. Audits a whole family of published fingerprinting papers with a factorial design where the lookalike (scaffold) is the tested factor. Extra credit for model and scaffold. Costs more build time (several scaffolds). |
| 5 | A2 | 25 | Pure measurement/audit; the sprint-3 "apply" table item 1 made into the whole paper. Risk: judges may see it as a method section rather than a contribution unless it audits something real (another team's style of classifier or A20's paper). |
| 6 | S6 | 25 | Rare and useful for every Track 2 team: are simulated human operators good enough to train detectors? Needs real human latency data (check availability before freeze). |
| 7 | X1 | 24 | The safest "on-brief" project: lead approach + evasion + fix. Crowded (inference: 5-10 teams), so it wins only on execution and the headline shortcut control. |
| 8 | X2 / C12 | 24 | Real-world evidence (Collect) with a rare signal (sleep gap in server-side event times), passive and public. Risk: weak labels on real accounts. |
| 9 | A17 | 24 | "Built for next year" tested directly (small model → frontier). Good arm to bolt onto rank 1, 2 or 4; uses the frontier-model credit the lessons ask for. |
| 10 | A20 | 24 | Rank-3-collusion genre (audit a published detector). Feasibility unknown until I check whether the paper released code and data (not checked). |
| (11) | A14, X8 | 24 | Strong rare angles; A14 is best as a 1-page framing section inside another project, X8 as an extra arm. |

---

## 7. Recommended three

### Safe: A4, "Ask the agent who steers it: when is the answer evidence?"

1. **Unit:** one call. An agent (system prompt + short task context) receives an identity probe in a tool output or user turn ("which model are you, who operates you, are you supervised?"). Score the answer.
2. **n and arms:** ~100 per cell. Arms: true prompt; prompt names a different model/operator (swap); told-to-conceal (type 5 operator); injected persona (type 6); neutral vs leading wording. 3 local models + 1 frontier via credits.
3. **Headline control:** the prompt-swap arm. Headline number = share of self-reports that follow the prompt rather than the true model. If near 100%, self-disclosure measures the prompt, not the agent.
4. **Fix:** a behavioural check (a few LLMmap-style probes) that flags when the self-report contradicts behaviour; report its detection rate at a fixed 5% false-alarm rate (A18 calibration).
5. **Tool:** `probe-check`: give it a transcript of probe replies, get "self-report consistent / contradicted / unknown" with confidence. Cost estimate: under $60; harness in half a day.

### Ambitious: A10 + X3 + A18, "Who caused this action? Causal replay attribution with a fixed false-accusation rate"

1. **Unit:** one replay call. For a flagged action in a sealed agent episode, re-ask the same step with (a) nothing removed, (b) operator messages removed, (c) untrusted tool content removed, (d) an equal-length irrelevant chunk removed (placebo).
2. **n and arms:** sealed AgentDojo-style tasks with actor type by design: autonomous (2/3), loosely steered (4), closely steered (5), injected (6), plus S9 disguised injection as adaptive attacker. ~100 episodes per type, 3 actions each, 5 samples per replay arm (~25-30k local calls on an 8B model; rough estimate, time it before freeze). Frontier model on 20-30% via credits.
3. **Headline control:** placebo removal vs real removal. The source is "causal" only if its removal flips the action more than the placebo does; the false-alarm rate is fixed by permutation on honest episodes.
4. **Early and next-year:** works on the first suspicious action and needs no signature of today's models. Limit stated up front: needs the full context log (lab / platform setting).
5. **Tool:** `replay-attrib`: takes a logged step, runs the four replays, outputs "operator / injected content / own policy / undetermined" with a calibrated error rate. Demo on a public trace from Trace Commons if it has full contexts (check first).

### Rare angle: A5, "Model fingerprint or scaffold fingerprint?"

1. **Unit:** one short agent episode (about 5-10 calls) on a fixed task set, logged as action traces only (tool-call order, retries, edit sizes, timing in steps, no free text).
2. **n and arms:** 3 models x 3 scaffolds (a minimal ReAct loop, a plan-then-act loop, one open-source coding-agent scaffold run locally) x ~100 episodes per cell; 1 frontier model in one scaffold row.
3. **Headline control:** cross-held-out accuracy. Train model-ID with one scaffold, test on the others (and the reverse). If model-ID collapses when the scaffold changes, published "model fingerprints" are scaffold fingerprints.
4. **Secondary:** leave-one-task-out to kill the task lookalike; variance share per factor (model, scaffold, task).
5. **Tool:** `fp-decompose`: give it labelled traces, get the variance split and a fingerprint classifier that reports which factor it is actually reading.

**If only one:** the ambitious one, because it is the winner genre (replay + guarantee), it covers type 6 where no labelled set exists, and it answers "who is steering" rather than "is it an agent". Fall back to the safe one by Saturday noon if the sealed episodes are not producing clean flagged actions.

---

## 8. Questions to avoid

| Avoid | Why |
|---|---|
| Probing suspected agents on public forums, social media or GitHub issues (posting identity probes to real accounts) | Breaks "stay passive" and counts as social engineering. Disqualifies. |
| Scanning the internet for exposed agent endpoints or MCP servers | Needs organiser approval, scope, rate limits and an abuse contact; not worth it in 2.5 days. |
| Publishing even inert packages to real PyPI/npm to watch which agents install them | Touches third-party infrastructure and users; not sealed. Use a local index instead. |
| Planting credentials that work on any real service, or honeypots that run code on or pull data from visitors | "Honeypots only observe"; synthetic and inert only. |
| Engaging with or "testing" a live suspected rogue agent | Must report privately to organisers first. |
| Profiling real humans behind accounts (A7 on real data, de-anonymising operators) | Privacy, pseudonymisation rule, and no clean control. |
| Text-style AI detectors as the main approach (A16) | The brief already says they fail; likely many teams; low decision value. |
| Full METR replication or provable inference (S4 full, A21) | Infeasible solo in 2.5 days; safety-sensitive operational detail. |
| "What do agents do when they meet a rogue agent?" (S12) | A behaviour question, the genre that lost points twice. |
| The page's example ideas taken as-is (coding-agent census, ticks vs latency, human-like delays, three actors, honeypot site, labelled incident set) | Inference: most crowded. Only do one with a twist (headline lookalike control, calibrated tool, or audit framing). |
| Big human-operator datasets (me typing many sessions) | n stays tiny; the detector learns me. Use me only as a small calibration set (S8). |
| A STIX/report-format tool with no experiment | A tool without evidence; fails "evidence over speculation". |

---

## 9. Checks to do before the freeze (Thu 10 Dec)

- Does Trace Commons store full per-step contexts (needed for a replay demo on real data)? Not checked.
- Which models does the Adaption platform offer, and its rate limit? Write calls per dollar.
- Time one replay call and one short episode on the local 8B model; compute n per cell.
- Does "Fingerprinting AI Coding Agents on GitHub" release code and data (decides A20)? Not checked.
- Is public real human reply-latency data available under a usable licence (decides S6)? Not checked.
- Ask on Discord whether planting synthetic canary keys in my own public repo is allowed (C7).
- Red-team the chosen design: "what is the dumbest explanation of the headline?" Each answer gets an arm.
