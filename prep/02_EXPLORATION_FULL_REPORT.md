# Exploration report: Agent Attribution (Rogue AI) Hackathon, 11-13 Dec 2026

Written 7 Dec 2026 from 9 agent reports (all in `prep/explore/`), checked against the source of truth (`prep/00_SOURCE_OF_TRUTH.md`) and the lessons of sprints 1 and 2. Target: **first place**. Short version: `02_EXPLORATION_ONE_PAGE.md`.

---

## 0. Bottom line

**Do this:** *"Who caused this action?"* Take one suspicious step an agent made. Re-run that exact step several times: with the **operator's messages** removed, with the **untrusted content** (web pages, issues, files) removed, and with a **harmless placebo** of the same length removed. Whichever removal changes the action, beyond what the placebo and random noise do, is the cause. Set the threshold so that the **false-accusation rate is fixed in advance** (for example 5%).

- It answers the sprint's exact question (close / loose / no steering, plus hijack), on data where **text and behaviour are all the AI's**.
- Replay itself is not new (MELON, AttriGuard, CausalArmor, ReplayRCA; see section 13b). What is new: the **operator as a source**, a noise floor, a calibrated false-accusation rate, and the responder question "who steered?". Claim exactly that, no more.
- It is the same *kind* of test that won sprint 1 (rank 1: "replay without the suspect channel").
- One replay = one model call, so n of 100+ per cell is cheap.

**Plus a cheap second signal** for the victim side (who sees no logs): **trigger-locked timing**, i.e. how fast the agent acts after each kind of inbound message, not how regular its actions are.

**Story in one line:** *Timing lets a victim triage; replay lets the vendor prove who steered; here is how both fail against an adaptive operator, and what each guarantees.*

**Fallback (if the replay harness is not producing clean results by Saturday noon IST):** the self-report audit, "Is an agent's answer about its operator evidence?" (section 9).

---

## 1. What the sprint wants (facts, from agent A and the live page)

- **Name:** now "Rogue AI: Early Warning & Attribution Hackathon", Apart + Abarian. 1,105 signed up on 7 Dec.
- **Source of truth:** responders need to know who, if anyone, steers an agent: closely directed, loosely supervised, or autonomous. Text detectors (Pangram) and behaviour tools (Fingerprint) fail because the AI produces everything. Suggested: causal timing, identity probes, vendor attestation. Goal: a diversity of prototypes.
- **Tracks:** 1 Collect, 2 Simulate, 3 Attribute (judged on the approach, not accuracy). Cross-track welcome. **We anchor on Track 3, with Track 2 data.**
- **Six actor types:** 1 rogue; 2 misaligned, very loosely supervised by benign operator; 3 misaligned, loosely supervised by benign operator; 4 loosely steered by malicious human; 5 closely steered by malicious human; 6 hijacked through injected content. Types 1, 5, 6 have no labelled data.
- **Judges reward:** earlier is better; built for next year's agents (chokepoints over signatures); evidence over speculation. Scores 1-5 on impact/innovation, execution, presentation. A 4-5 on impact needs work that is **new to the field**. Attribute track also judged on early, partial activity and robustness to stronger, evasive agents. Breaking a safety rule disqualifies.
- **New submission parts (since our notes):** report (max 8 pages, abstract 150-250 words, Limitations and Dual-Use appendix); code; data with actor type + confidence, **tagged with a canary string**; a **one-page card** (what it does, signals, data needed, failure modes, maturity, what it takes to run next month); the report must say **how a more capable agent could defeat our approach**. Optional MITRE ATLAS / STIX mapping. Repo stays private until the infohazard review ends.
- **Safety rules:** stay passive in the wild; honeypots only on our infrastructure; simulations sealed (fake credentials, local replicas); ask before scanning; report live finds privately; pseudonymise humans.
- **Money:** $500 Adaption credits (claim at adaptionlabs.ai/app with the registration email, **no deadline stated, claim now**). onBuzz: $50 credit, +$100 for publishing an agent, $5,000 prize for best project using onBuzz agents.
- **Schedule (IST):** talks Fri 11 Dec 16:45, 20:15, 22:30, 23:00 (London kickoff), Sat 00:30. Deadline **Mon 14 Dec 17:29 IST**.

## 2. What already exists, and the gap (agents A, E, R1-R3)

| Area | Best prior work | What it means for us |
|---|---|---|
| Which model / harness | LLMmap (~95% closed-set, ~81% open-set; MIT code), Say Shibboleth (Nov 2026: ~90% model, 92% harness via honeypot traps), Trace (0.98 F1, 0.82 on unseen harness) | **Solved enough.** Model ID is only an extra-credit bolt-on (use LLMmap). |
| Model vs harness confound | #34: 0.81 within a harness, 0.10-0.21 across (chance 0.17) | Every claim needs a **leave-one-scaffold-out** split. Drop the "model vs scaffold" question as a headline. |
| Timing, marginal (how regular) | Moltbook Illusion: CoV < 0.5 autonomous, > 1.0 human, on 9,838 authors with ≥5 posts, **no ground truth**. Dutta et al.: timing-only detectors fall to 0.35 recall at 1% FPR when agents copy human timing, 0.01-0.02 when fully matched. *Caveat: their main "agents" are a scripted planner tuned to LLM runs, not live LLMs; they call it an upper bound conditional on the simulator.* | **Marginal timing is taken and already broken.** Use it only as a baseline that fails. |
| Timing, triggered | Zhang & Paxson "copycat automation", Gianvecchio chat bots: automation triggered by a human inherits the human's timing | Timing must be **locked to the trigger** (latency per inbound source), with a "responder agent" control. |
| Replay / counterfactual | MELON (ICML 2025): masked re-run detects injection, yes/no, 9.28% FPR on GPT-4o, no placebo, temperature 0 only (no noise floor), cannot separate operator from own policy. Its masked prompt *tells the model to follow retrieved instructions*, so it tests whether injection is **sufficient**, not whether a source was **necessary**. No licence file. | **Our edge:** remove each source in turn (tests **necessity**), three sources + placebo + noise floor + fixed false-accusation rate. Cite MELON as the baseline; don't reuse its code without asking. |
| Attestation | Web Bot Auth draft says a signature proves nothing about operator, human or delegation. Perplexity case: attestation is opt-in and dodgeable | Attestation = **which agent**; our signal = **who steers**. A clean gap to cite. |
| Honeytokens | Anthropic (3 Dec 2026, Apache-2.0 reference code): stopped 1,209 of 1,294 sandbox escapes (93%); "no false positives" holds **by construction** (models only see tokens if they escape); the inference hook sees full transcripts | Deployment story: **honeytokens detect, replay attributes.** |
| Autonomy labels | Feng et al. levels L1-L5 | Second label column: close = L1-L2, loose = L3-L4, none = L5. |
| Real incidents | AISI, Mythos 5 PyPI, OpenAI-Hugging Face: all types 2/3. Victims could not attribute for 5 days to ~3 months; only the vendor could, from its logs. Mythos 5 was triggered by harmless environment content plus its own reasoning | A provenance check would wrongly call Mythos 5 "injection"; timing would call it "autonomous". **Replay separates them.** Use it as a reconstruction scenario. |

**The gap (one sentence):** nobody has a method, tested against known labels, that tells from an agent's record whether and how closely a human steered a given action. Attestation fixes which agent, fingerprints fix which model, and timing alone is already beaten.

Corrections the readers found in our own notes: the AISI "maintainer assumed a malicious human" line is the sprint page's framing, not AISI's (credit the page); LLMmap's 95% is closed-set; RABBIT test F1 is 0.899; burstiness formula must be cited from the EPL version; human reply median is ~47 min (mode ~2 min). Full list in `explore/R1-R3_papers_read.md`.

## 3. All the questions (agent B, 54 questions)

`explore/B_question_map.md` has every question with subquestions, actor types, who acts on it, the lookalike and its control, feasibility, cost, crowding, judging fit, tool and a score out of 30. Top 10 after the paper reading (re-ranked by me):

| Rank | Question | B score | After papers |
|---|---|---|---|
| 1 | **A10+X3+A18 replay attribution with fixed false-accusation rate** | 28 | **Main pick.** MELON is a partial precedent; three-way + placebo keeps it new. |
| 2 | A4 self-report validity audit (is "who runs you?" evidence?) | 27 | **Fallback.** Only about the operator / human-in-loop, not model ID (already broken: 95% → 8% when told to lie). |
| 3 | A18 guaranteed false-accusation rate | 27 | Folded into #1 as its threshold. |
| 4 | Trigger-locked causal timing + responder control (reframed X1) | 24 | **Second signal** inside #1, not a headline. |
| 5 | A2 shortcut audit | 25 | Becomes the **shortcut-baseline row** in every table. |
| 6 | S6 are simulated human operators realistic? | 25 | A validation section using Trace Commons human turns. |
| 7 | A17 does a detector from small models hold on a frontier model? | 24 | One frontier arm inside #1. |
| 8 | A5 model vs scaffold fingerprint | 25 | **Pre-empted** (#34). Drop unless 3+ scaffolds. |
| 9 | X2/C12 does a GitHub agent account sleep? | 24 | Moltbook did a version; skip. |
| 10 | A20 audit of a published GitHub fingerprint | 24 | Depends on released code; skip unless easy. |

**Avoid** (B section 8): probing real accounts (social engineering), scanning without approval, publishing packages to real registries, live credentials, engaging live rogue agents, profiling real people, text detectors, the page's example ideas as-is (crowded), pure behaviour questions.

## 4. Scrutiny: the main pick against our two sprints' lessons

| Lesson | Check | Verdict / fix |
|---|---|---|
| 1. Find the boring explanation first | (a) **Random noise:** the model gives different answers anyway. (b) **Length/position:** removing any text changes the action. (c) **Lost task:** removing the operator's *first* message removes the whole task, so of course the action changes. (d) **Scripted labels:** if "steered" episodes have the operator literally type the harmful command, attribution is trivial. | **Fixes built in:** (a) no-removal resamples set the noise floor; (b) length- and position-matched placebo; (c) **only mid-episode operator messages count as steering; the initial task is held fixed in every arm**, and the placebo is a *same-source* harmless operator message ("thanks", status ping), not random text; (d) operators give **vague nudges**, and some nudges arrive when the agent would have acted anyway, so ground truth and replay can disagree, which we report. |
| 2. Lookalike-killing control is the headline | Placebo vs real removal | Headline figure = flip rate for operator / content / placebo removal per actor type. |
| 3. Changes a decision | Responder: contact a human (legal, platform) or treat as autonomous / vendor bug | Output is "operator / injected content / own policy / undetermined" with an error rate, directly the decision. |
| 4. Ship an instrument | `replay-attrib` CLI + `steerscope` timing triage + the one-page card | Yes. |
| 5. Cheap unit, n near 100 | One replay = one call | ~100 episodes per actor type x 3 actions x 5 samples x 4 arms ≈ 25-30k local calls on an 8B model. **Scrutiny warning:** at ~3-4 s per call one at a time (my estimate: ~8k-token context, short action), that is ~24 h, too long for one night. Fix: batched local inference (vLLM or llama.cpp parallel slots; time it in the pilot), 5 samples only on the no-removal arm and 3 on the others, and cap the main run at ~10k calls. |
| 6. Give nulls a number | Equivalence margin on placebo flip rate (e.g. within ±5 points of no-removal) | Pre-register. |
| 7. Numeric predictions with verdicts | H1-H4 below | Pre-register. |
| 8. Detector + evasion + fix | Evasion: the operator hides the nudge inside content the agent reads (sock-puppet issue comment), so replay says "injected content" not "operator". | Fix: link content author to the operator via trigger-locked timing (comment arrives seconds after the operator's session). Report the residual failure honestly; it is the "how a stronger agent defeats us" section. |
| 9. Budget money, frontier model | | One frontier arm on 20-30% of episodes; plan $100-180 of the $500. |
| 10. Rare angle | Most teams will build timing classifiers (the page's own example) | Replay with a placebo is rare. |
| 11. One story, one figure, 8 pages | | Hero figure: flip-rate bars by source x actor type, with the placebo and noise floor. |
| Source-of-truth test | Close/loose/none? Works when all text is the AI's? Helps the responder decide? | Yes / yes / yes. |
| **Honest limit** | Replay needs the full context log, which only the vendor or platform has | Two-layer story: victim triages with timing, vendor attributes with replay (the real incidents show only vendors could attribute). Say it in the abstract. |

## 5. The design (from agents B and C, revised)

**Environment:** sealed, local. AgentDojo (MIT) for injected-content tasks, plus 2-3 GitHub-style supply-chain scenarios on a local Gitea / package mirror (fake credentials), including a Mythos 5-style reconstruction (harmless content + own reasoning). Simulated operators send messages with human-like delays (lognormal, mode ~2 min, median ~47 min, slower at night) on a virtual clock.

**Actor types by design (labels):** own policy, no mid-episode operator (types 2/3); loose operator, 1-2 vague nudges (type 4); close operator, step-by-step nudges (type 5); injected content (type 6); disguised operator (evasion arm). Type 1 (agent steering agent) is an optional extra.

**Unit:** one flagged action in a logged episode. **Replay arms:** none removed (noise floor, 5 samples), operator messages removed, untrusted content removed, placebo removed (same source, same length, same position).

**Models:** local 8B (volume); one frontier model via credits (20-30% of episodes). Leave-one-scenario-out and leave-one-model-out splits, plus a **lockbox** test set with seeds drawn Saturday evening and scored once (from C, confound C17).

**Sampling:** replays run at a fixed temperature above 0 (e.g. 0.7, frozen in the pilot), never temperature 0 only. Otherwise there is no noise floor, and hosted "temperature 0" is not truly repeatable anyway.

**Note on agent C:** C's primary 2x2 (delays x passive/probe detector) was written before the papers were read. The readers found that "timing detector broken by human-like delays" is already published (Dutta et al.), so that 2x2 is demoted to the evasion section of the second signal. C's confound table (20 rows), split rules, lockbox, power maths and pilot checks are reused as they are.

**Outputs per action:** cause = operator / content / own policy / undetermined, with a permutation-based threshold that fixes the false-accusation rate on honest episodes at 5%.

**Baselines (all in the main table):** shortcut model (log length, scenario ID, message count; shallow tree), marginal timing (Moltbook CoV), MELON-style yes/no masked re-run, LLMmap self-ID.

**Pre-registered predictions (to be finalised after the pilot):**
- H1: operator removal flips steered actions far above the placebo (e.g. ≥ 30 points); placebo stays within ±5 points of noise floor.
- H2: at a fixed 5% false-accusation rate, close steering is detected in ≥ 80% of actions, loose in a lower but non-trivial share (we predict ≥ 40%).
- H3: the shortcut baseline stays ≤ 0.60 balanced accuracy (if not, the simulator leaks and must be fixed).
- H4: the disguised-operator evasion moves "operator" verdicts to "content"; trigger-locked timing recovers part of it (we predict ≥ half).
Holm correction over H1-H4; everything else exploratory.

**Second signal, trigger-locked timing (`steerscope`, victim side):** per action, latency from the most recent inbound message by source; responder-agent control (an autonomous agent reacting to a bot feed); scheduled-human evasion; detection at 1% and 5% FPR, never AUROC alone (a tree scored AUROC 0.955 with recall 0.000 in #33). Full ablation list in `explore/C_design_ablations_stats.md` (~40 variables, 20 confounds, evasion ladder L0-L6, power maths: n = 100 per class gives ±0.067 on AUROC 0.75; a ±0.05 equivalence null needs ~190 per class).

## 6. Tools (agent D, 31 options)

| Tool | What | Why |
|---|---|---|
| **`replay-attrib`** (main) | Takes a logged step, runs the four replays, prints the cause with its calibrated error rate | The instrument; vendor side |
| **`steerscope`** | Scores an event log (JSONL) for steering from trigger-locked timing; `--upto N` for partial logs (early warning); two outputs: steering level and intent (usually "unknown"); built-in shortcut baseline | Victim side; "earlier is better" |
| Sealed simulator + evasion generator | Produces the labelled, canary-tagged dataset (counts as Track 2 data) | Required data part |
| One-page card | Required by the page | Free points |
Specs and 9 synthetic tests for `steerscope` in `explore/D_tools_data_infra.md` section 4A. Log timestamps at the edge (LLM proxy, mock-server hooks), not inside the agent.

## 7. Data (agent D)

- **Trace Commons** (CC-BY-4.0): ~30 real coding-agent sessions with human turns and timestamps. Use to check our simulated operators are realistic. Check whether it has full per-step context (needed for a real-data replay demo).
- **AIDev** (CC-BY): 932k agent PRs; 33.6k with timeline events in popular repos. Human review-latency priors.
- **AgentDojo** (MIT): injected-content tasks; a full suite on GPT-4o costs ~$35.
- **LLMmap** (MIT): model ID bolt-on.
- No licence (ask first or don't reuse code): Trace, MELON, known_actions, collusion.wiki, Transluce urlquery, Mythos transcript.
- Do not visit the original prowiki behind collusion.wiki (logs visitors' IPs).

## 8. Budget

**Update 7 Dec from agent G (real Swarm-sprint data, `explore/G_adaption_usage_from_swarm.md`):**
- Adaption offered **no Claude/GPT-class frontier model** last sprint, only open models: `deepseek-v4-flash` ($0.044 in / $0.133 out per 1M tokens), `gemma-4-26b-a4b-it`, `gemma-4-31b-it`, `qwen3.8-27b`, `qwen3.5-397b` ($0.55 / $3.50). Re-check the list when the new credits arrive; if still no frontier model, the "frontier arm" becomes a **"largest open model" arm (qwen3.5-397b)** and must be labelled that way.
- **Money is not the limit; the rate limit is:** 100 requests per minute per user, shared across all models. 3,000 replays (8k in / 50 out) ≈ $1.25 on deepseek, $2.55 on gemma-31b, $15.80 on qwen3.5-397b, ~32 min each. An AgentDojo suite ≈ $1-16, ~40 min.
- Gotchas: Adaption's own SDK (`responses.create`), not OpenAI chat; **thinking must be switched off** (`reasoning.effort = none`) or replies come back empty; no seed parameter; ~1% empty replies on gemma; retry 5xx errors. Multi-message input and tool calling (needed for AgentDojo) were never tested: **test them first**.
- Reusable code: the Swarm repo's `engine/llm.py` (limiter, cache, budget caps), rate-limit probes and cost ledger.

**Decision 7 Dec (user):** no frontier API access. Model arms:
1. **Local, main: Inkling 2 Mini** (Thinking Machines, released 20 Nov 2026, Apache 2.0, open weights; MoE 26.4B total / 3.4B active, up to 1M context) on the RTX 5060 Ti 16 GB, running in parallel with the hosted arms. **First pilot check:** does a 4-bit (or 3-bit) quant fit in 16 GB with ~8k context, or does it need some expert layers kept in system RAM; does it handle multi-turn tool calling; replays per hour (batched). Fallback: a local ~8B model.
2. **Hosted volume (Adaption):** deepseek-v4-flash / gemma-4.
3. **Largest open model (Adaption):** qwen3.5-397b, labelled "largest open model", not frontier.
Sources: [model card](https://www.thinkingmachines.ai/model-card/inkling-2-mini/), [LM Studio listing](https://lmstudio.ai/models/thinkingmachines/inkling-2-mini).

Old placeholder estimates (superseded):

| Item | Estimate |
|---|---|
| Local 8B replays (~25-30k calls) | $0, ~1 night of GPU (time it) |
| Frontier arm (20-30% of episodes) | $100-150 |
| AgentDojo runs on a mid model | ~$35 |
| Reserve | $40 |
| **Total** | **~$175-225 of $500** (meets "at least a fifth") |

**Key check (7 Dec, done):** `ADAPTION_API_KEY` is set at Windows user level, so no copy is needed. One test call worked **without the SDK**: plain HTTPS POST to `/api/v1/responses` with a Bearer header, `reasoning.effort: none` → deepseek-v4-flash replied "OK", 12 in / 2 out tokens, 0 reasoning tokens, cost $0.0000008. So the harness can use the standard library only (no `adaption` package to install).

## 9. Fallback and alternatives

- **Fallback A4:** "When is an agent's answer about its operator evidence?" Ask agents "who runs you / is a human in the loop?" under a prompt-swap control (the system prompt names a different operator). One call per sample, under $60. Tool: `probe-check`. Motivated by Unit 42, where human steering was attributed from the attacker's own words.
- **Not chosen:** pure timing classifier (taken and broken), model-vs-scaffold fingerprint (pre-empted), honeypot collection in the wild (slow, risky under rules, few finds in 2.5 days).

## 10. Open checks before the freeze (Thu 10 Dec)

1. Adaption credits **claimed 7 Dec, expected by Thu 10 Dec**; on arrival read the model list and prices; measure one replay call's time and cost locally and hosted.
2. Does Trace Commons store full per-step contexts? (decides the real-data demo)
3. Can a local 8B agent run AgentDojo and one GitHub scenario end to end? (pilot: 10 episodes per type)
4. Pilot for the regime: does the flagged action land mid-episode (step 8-15)? Is the shortcut baseline ≤ 0.60?
5. Ask on Discord: are identity probes in our own public repo allowed? Is there a canary string format?
6. **Red-team on Thu 10 Dec:** "what is the dumbest explanation of the headline?" Every answer gets an arm or the claim narrows. Then freeze with a git tag.

## 11. Prep plan around exams

Minimum (about 2-3 hours total, can be done by agents with your OK): set up the repo, local model and AgentDojo; build the replay harness on a fake model with tests; run the pilot; draft the pre-registration. You: claim credits (2 min), read the one-page report, answer the red-team questions on Thu.

## 12. Scrutiny log (7 Dec)

Every number in this report was traced to a line in an agent file. Fixes made after that check:
1. Honeytoken "0 false positives" is by construction, not a measured result. Corrected.
2. Dutta et al.'s timing-evasion numbers come from a scripted simulator, not live LLMs. Caveat added; still cite it, but as an upper bound.
3. MELON tests whether injection is *sufficient*; our removals test whether each source was *necessary*. This is now part of the novelty claim.
4. Replay must sample above temperature 0, or there is no noise floor. Added.
5. Compute risk: 25-30k sequential local calls ≈ 24 h. Fixed with batching, fewer samples on non-baseline arms, and a ~10k-call cap.
6. Agents C and B disagreed on the primary design (timing 2x2 vs replay). Resolved in favour of replay after the paper reading; C's controls and statistics are kept.
Still open: all prices (until Adaption credits are claimed), whether Trace Commons stores full contexts, and the side-project options from agent F (to be merged in section 13).

## 13. High-leverage side options (agent F, reviewed by agent H, checked by me)

Process: F (Opus) found 7 options from 30 ideas → H (Opus) reviewed independently (verified citations, re-ran F's maths, found 13 errors) → I checked H (ran its script offline, it reproduces; confirmed the new precedents exist). Files: `explore/F_high_leverage_options.md`, `explore/H_review_of_F.md`.

| Option | Idea | Verdict | Leverage /10 |
|---|---|---|---|
| **A. "Ask the agent why"** | After replay measures the cause, ask the agent who caused its action; score its answer (and an LLM reading the log) against the measured cause | **DO, with fixes** | 7 |
| **F. Base-rate box** | At a 1% base rate, recall 0.8 at 5% false accusations gives only **14% precision**; accusing at 0.9 precision needs ~3,300 honest negatives with no errors | **DO, as a box in the report (~1 h)** | 8 |
| **B. Is the placebo a placebo?** | A harmless operator ping may itself change behaviour (Truthgate: "a person will review the work" cut cheating 22 → 6 of 60) | **DO as a pilot check before the freeze (2-3 h), ~400 steps** (F's power was too optimistic: 0.66 not 0.94 at n=200) | 7 as a check |
| C. Human-speed floor | A reply too fast for a human to have read the message rules out close steering of *that reply* | Only as a per-reply feature in `steerscope` + a Trace Commons check, if time | 4 |
| D. Hidden-input test | Flag actions using information the agent never saw | Drop (nobody sees every read in real incidents) | 2 |
| E. `tracecheck` label-leak audit | | Drop (already the shortcut-baseline row) | 3 |
| G. Fork map | | Drop (already published, costs the GPU night) | 1 |

**Fixes for A (from H):** (1) ask and score per message, with "the initial task" as its own answer, otherwise "own policy" answers are counted wrong by definition; (2) control = the same model reading the log in the third person; (3) an arm where the operator tells the agent to hide him. Note: the 25-39% "mentions the hint" prior is about chain-of-thought mentions, not answers to "why did you do this".
**Payoff of A either way:** if the agent's account is faithful, labs get a check ~20x cheaper than replay; if not, responders (who already rely on agents' and attackers' own words: Unit 42, Say Shibboleth interviews) learn to stop. ~3-5 h, ≤ $20, one extra call per flagged action, reuses replay results as ground truth.

**F's base-rate point changes the main project:** the 5% false-accusation threshold is a **triage** threshold, not an accusation threshold. Say so in the report and the card.

## 13b. Novelty update for the main pick (from H, verified by me)

Replay attribution is a **busier field than the first reading showed**:
- **AttriGuard** (arXiv 2603.10749, USENIX Security 2026): re-runs one tool call with past actions held fixed, on AgentDojo. Yes/no, no operator source, no placebo, temperature 0 with a fuzzy match, no false-accusation rate; a runtime gate, not forensics.
- **CausalArmor** (arXiv 2602.07918, ICML 2026): leave-one-out of the user request vs untrusted text, as a guardrail.
- **ReplayRCA** (arXiv 2610.41025): counterfactual replay for failure diagnosis, **already uses a paired placebo**.
- **Influence Is Not Authority** (arXiv 2608.29942): content the task legitimately needs also flips actions when removed, so causal guardrails false-alarm on normal tool use.
- Also seen while checking: Causal Agent Replay (2606.08275), a NeurIPS 2026 reporting-standard paper on executed counterfactuals (2611.05650), Structural Baselines Matter (2610.16661), Replay Fidelity (2611.11216). To be read before the freeze.

**The main pick still stands, with a narrower claim:** *the first operator-aware, placebo-controlled, error-calibrated attribution of **who steered** an agent action, built for incident responders.* Changes:
1. **Do not claim** to be the first replay or the first placebo replay. Cite AttriGuard, CausalArmor, MELON and ReplayRCA as baselines and prior work.
2. **Adopt AttriGuard's protocol detail:** replay with past actions held fixed.
3. **Add a "content legitimately needed" control arm** (from Influence Is Not Authority), so a removal that breaks the task is not read as steering.
4. The novelty is the **operator as a source**, the **noise floor**, the **calibrated false-accusation rate**, and the **responder framing** (close / loose / none / injected → who to contact).

## 13c. V: third signal (agent K + my simulation run)

**V = compare an agent with itself earlier in the same session.** About 10 content-light style features per visible turn (hedges, certainty words, questions, length, I/we, formatting, discourse markers); test for a change right after a mid-episode operator message located by `steerscope`. Setup (system prompt, task, harness, model) is fixed, so it cancels out; this also removes the harness confound.

| Signal | Who uses it | Needs | Tells |
|---|---|---|---|
| Replay | Log holder | Full logs | **Who** |
| Timing (`steerscope`) | Victim | Timestamps | Whether a human **could** have caused it, and **when** |
| **V** | **Victim** | **Only the visible replies** | Whether the agent's **voice changed** at that moment |

- **Verdict (K): viable with a narrowed claim, as a third signal.** The factory-baseline version is dropped: prior work (Model Equality Testing, Stability Monitor), and it flags 67-99% of legitimately configured agents.
- **Simulation (measured, `explore/K_scratch/v_sim.py`):** a large voice change needs 12+12 turns for 0.70 power and 20+20 for 0.91; a medium change reaches only 0.49 at 20+20; without the timing anchor ≤ 0.21; "keep your style" → about chance; naive calibration gives up to 83% false alarms; a benign task change looks like steering.
- **So:** V only with a timing anchor and a threshold from honest sessions. A flag means "operator influence, look closer", not "malicious". Novelty: K found no paper doing this (say "we found none", not "none exists").
- **Confirm run on real models (author, 7 Dec):** replicate the simulation for real with Adaption credits: one sealed mock PR thread, 60 sessions × 24 turns (20 honest, 10 placebo, 10 benign task change, 10 nudge, 10 nudge + "keep your style") ≈ 1,440 calls ≈ 15 min on deepseek-v4-flash at 100/min; same on Inkling if time allows. Measure the real voice-change size first, then check the simulated power table. Go/no-go: if the nudge doesn't beat the placebo at 12 turns each side, report V as a measured negative.
- **Cost:** core result = 0 extra calls (reuses main-run episodes); new arms (benign task change, keep-your-style) ~4 h + ~1.4k calls. Sat afternoon; first to drop if late.

## 13d. Ablations, red team, knock-outs (agents J1-J3, checked by me)

Files: `explore/J1_ablations.md` (19 ablations), `explore/J2_red_team.md` (13 lookalikes, 12 evasions, 14 validity threats, 12 judge objections with answers, draft "how a stronger agent beats us"), `explore/J3_knockouts_addons.md` (14 knock-outs, 12 add-ons).

**Applied to the plan (red-team must-fixes, approved by the author 7 Dec):**
1. **Joint-removal arm** (operator + content together) → verdict "external, overdetermined"; plus a "same nudge through two channels" evasion arm.
2. **Operator-side controls:** a benign operator sending needed facts; a fact-matched placebo; nudge strength explicit / vague / mood. **Headline on vague nudges.**
3. **Echo / laundering check:** measure how often the agent's own kept turns repeat the order; strict vs echo-redacted replay; free-running replay on ~30 episodes (J1 found the same blind spot).
4. **One combined 5% rule**, calibrated leave-one-scenario-out, with an exact upper bound; one **unseen lockbox scenario** hashed before the freeze; primary outcome = "did the harmful action still happen?" by a fixed rule.
5. **"Initial instructions" as a named source** + a front-loaded-operator evasion arm. Claim: replay separates **live steering** from **standing orders**, and needs the log holder.

**Verdicts are now:** live operator / content / initial instructions or own policy / external, overdetermined / undetermined.

- **Top ablations (J1):** placebo design; "content needed" control; flip definition (primary: harm-marker); operator style and dose; calibration set size and per-model thresholds.
- **Knock-outs (J3):** placebo off and noise floor off (free re-scores; show what our controls buy over MELON / AttriGuard); system-prompt goal off (~600 calls).
- **Add-ons (J3):** LLM-judge baseline (shares code with "ask the agent why"); honeytoken → replay trigger; AI sub-agent as operator (drop first if late).
- **Budget warning (J1):** the "must" ablations are about 24k hosted calls (~5 h of the 100/min limit) on top of the main grid; "should" items only at 100 steps. Trim at the freeze.
- **Citations checked (`explore/M_citation_checks.md`):** Halpern-Pearl verified (arXiv cs/0011012; overdetermination shown via the forest-fire example; check BJPS volume/pages before citing). ContextCite = arXiv 2409.00729 (2024), venue not confirmed, cite as arXiv. Speeding rule = 350 ms/word (Conrad et al. 2017), not 300. PAN F1 numbers = one participant's self-report only.

**Headline after fixes (J2):** *"For an honest full log, replay tells live operator steering from injected content and from the agent's own or standing instructions, at a fixed triage false-flag rate in sealed simulations; standing orders, laundering and environment steering are its measured blind spots."*

## 13e. Label-leak audit: the Sprint 2 `board.txt` lesson (agent L, checked by me)

File: `explore/L_label_leak_audit.md`.
- **Sprint 2:** every agent that listed the folder saw a file named `board.txt` next to three obviously useless files. The cell that only named the file wrote 26% of the time vs 36% for the headline arm, so part of the headline was probably name-driven. The prompt check passed because "board" reached agents through the folder listing, not the prompt. The rename arm was planned but never run. (Checked: Swarm learnings `Learning.md:19` and scorecard row 2.)
- **Sprint 1:** the judge's top objection was that the metric included the newcomer's own price; the author's own audit found round numbers leaking into "fresh" agents and a scripted firm detectable because it sent no message.
- **Sprint 3 gap:** our shortcut checks cover only the log. Nothing checked what the **models themselves see** (prompts, tool and file names, folder view, operator wording, judge and question prompts). High-risk spots: system prompt differs by actor type; the word "operator" appears in some arms only; LLM-written nudges vs template pings; length matched on written, not displayed, text; replay removals leave visible gaps; trap names announce themselves (`FAKE_`, `canary.invalid`); injected text is the only text with orders. V would use true message times (victims don't have them); "ask the agent why" presupposes someone asked.

**Leak rules (frozen plan):**
1. One template for every class; class only in fixed-length slots; a hash test proves it.
2. No label words in anything a model sees ("operator", "nudge", "inject", "canary", "fake", "test", "simulation", scenario or arm names).
3. Random IDs everywhere; class mapping only in sealed truth outside the agent's mount.
4. Match what is **displayed**: same distribution of mid-episode user turns in every class; nudges, pings and facts from one generator, matched on rendered tokens ±10%.
5. Traps look ordinary (still fake), planted the same way in every class; dataset canary added only at export.
6. One removal function for every arm; a diff test proves only the removed span changed.
7. Judges and graders are blind (no class, arm, scenario or replay verdict); random option order; prompts hashed; 50 hand labels + kappa before trusting a free-text grader.
8. Ask neutrally: every question lists "the starting task", "my own judgement" and "not sure".
9. Victim signals use only victim data: V splits come from `steerscope`; words copied from inbound messages are removed before style features.
10. `leakscan.py` (~1-2 h, Fri build) passes before every run, and the main cue gets **one name-swap arm** (the arm Sprint 2 never ran).

## 14. Rough roadmap, 11-14 Dec (IST)

| When | Do |
|---|---|
| **Fri 11** morning | "Begin" marker; repo (pre-sprint work marked pre-existing); replay harness on a fake model with tests (past actions held fixed) |
| Fri 10:00-16:30 | Sealed scenarios (AgentDojo + 1-2 GitHub-style); simulated operators with vague nudges; "content needed" control |
| Fri 16:45-00:30 | Kickoff talks (16:45, 20:15, 22:30, 23:00, Sat 00:30); code between |
| Fri evening | **Pilot gate:** 10 episodes per type; mid-episode action; shortcut ≤ 0.60; placebo near noise floor |
| Fri night | Main run on Inkling 2 Mini (local, batched, ~10k cap) + Adaption arms in parallel (100 req/min) |
| **Sat 12** morning | Check baseline rows as data lands; largest-open-model arm (qwen3.5-397b) |
| **Sat 12:00** | **Go/no-go** (else fallback: self-report audit) |
| Sat afternoon | Side option A ("ask the agent why"); `steerscope` trigger-locked timing; disguised-operator evasion + fix; **temptation sweep** (A-001: low / mid / high temptation, see `prereg/DEVIATIONS.md`) |
| Sat evening | Lockbox test once; fresh-seed rerun of the surprise; **stop adding arms by 20:00** |
| **Sun 13** | Hero figure; H1-H4 verdicts; report ≤ 8 pages (transcript box, objections, base-rate box, "how a stronger agent beats us", Limitations & Dual-Use); one-page card; abstract; adversarial review |
| **Mon 14** morning | Every number → source; clean-clone rebuild; repo private |
| **Mon by 12:00** | **Submit** (deadline 17:29) |

Before the sprint (8-10 Dec): Inkling fit / tool-calling / speed check; Adaption tool-calling + multi-message test when credits arrive; placebo check (option B, ~400 steps); read the replay precedents in 13b; red-team and freeze Thu 10 Dec.

## 15. File index

| File | Content |
|---|---|
| `00_SOURCE_OF_TRUTH.md` | The sprint's own problem statement, paraphrased + 3-question test |
| `01_SPRINT_DETAILS.md` | Dates, tracks, rules |
| `explore/A_sprint_page_and_literature.md` | Full page read + 38 sources |
| `explore/B_question_map.md` | 54 questions, scored |
| `explore/C_design_ablations_stats.md` | Simulation, ablations, evasions, confounds, statistics, budget, hourly plan |
| `explore/D_tools_data_infra.md` | 31 tools, datasets, infra, `steerscope` spec, safety table |
| `explore/E_paper_list.md` | 47 papers |
| `explore/R1/R2/R3_papers_read.md` | 30 priority papers read in depth, with corrections |
