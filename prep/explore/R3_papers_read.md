# R3: papers read (rows 29, 30, 32, 33, 34, 37, 40, 44, 45, 47 of E_paper_list)

Read 2026-12-07. Each paper was opened (arXiv abs + full PDF/HTML, ACL Anthology PDF, or the publisher page). Numbers below come from the paper, with section/figure/table given. "[I]" = my inference, not the paper's claim. No paper was blocked.

Corrections to E_paper_list are marked **CORRECTION**.

---

## #29 A Poissonian explanation for heavy tails in e-mail communication

- **Authors / year / link:** R. Dean Malmgren, Daniel B. Stouffer, Adilson E. Motter, Luís A. N. Amaral. PNAS 105(47):18153-18158, 2008; arXiv 0901.0585 (posted Jan 2009). https://arxiv.org/abs/0901.0585
- **CORRECTION:** E says "3,188 accounts". The raw data has 3,188 accounts (European university, 83 days, 1 s timestamps), but the analysis uses only **394 users** after removing spammers, listservs and low-activity accounts ("Empirical patterns", SI S1).
- **What they did:** Human e-mail gaps look like a power law. They show the heavy tail comes from daily and weekly cycles plus short "active intervals" (bursts once you start doing e-mail). Model: a periodic (non-homogeneous) Poisson process starts sessions; each session adds N_a extra events at a fixed rate.
- **Key numbers:**
  - Model rejected at 5% for **1 of 394 users**; the truncated power-law null rejected for **344 of 394** (Results, Fig. 5A).
  - Rate model: ρ(t) = N_w · p_d(t) · p_w(t), period one week (Eq. 1). Example users: N_w 4.7-21.9 active intervals/week, ρ_a 1.7-10.7 events/hour (Fig. 3).
  - The null model under-predicts gaps of 16-32 h (consecutive workdays) (Fig. 2).
- **Method we can borrow:**
  - **Generator for simulated human operators** (S6, S8, D tool #23): sample session starts from a day-of-week × hour-of-day profile, then a burst of N_a messages at rate ρ_a. Fitting needs only timestamps.
  - **Area test statistic** A = ∫|P_data(u) − P_model(u)| du with u = ln τ (Eq. 2), plus **Monte Carlo hypothesis testing** (because parameters are fitted on the same data). This is a ready realism test for S6: "is this simulated operator's timing consistent with real humans?"
  - No code released.
- **Confound / critique for us:**
  - Heavy tails and burstiness in human timing come largely from the **calendar**, not from decisions. So a burstiness statistic (B, CoV, A11) partly measures "is there a day/night cycle", which a scheduler or a cron with office hours can fake [I].
  - The reverse also holds: an autonomous agent triggered by human-made events (issues, e-mails) inherits their circadian rhythm [I]. Circadian evidence shows a human somewhere upstream, not that a human steers the agent.
  - Data is pre-2004 university e-mail, one activity type, and the time span is short.
- **Applied to our plans:**
  - Strengthens **C12/X2** (circadian sleep-gap test), but also gives the main lookalike: the gap may come from upstream human events, not the steerer. Control: use the time of the agent's **trigger** versus its **action** (causal), not raw action times.
  - Strengthens **S6** (gives a principled generator + goodness-of-fit test). Weakens **A11** as a standalone signal.
  - Informs D tool #4 (human-latency reference) and #23 (puppeteer).
  - **Design decision:** simulated human operators in our sim use a Malmgren-style generator (circadian × weekly × cascade), not i.i.d. lognormal delays. We report the area-statistic p-value against real human data (AIDev reviewer events) as the realism check.
- **Novelty threat:** No. It is about human timing only, with no agents.

---

## #30 Evolution of Conversations in the Age of Email Overload

- **Authors / year / link:** Farshad Kooti, Luca Maria Aiello, Mihajlo Grbovic, Kristina Lerman, Amin Mantrach. WWW 2015. https://arxiv.org/abs/1504.00704
- **CORRECTION:** E's "half reply in under ~1 hour (press summary)". The paper's figure is a **median of 47 minutes**. The "most likely reply time ~2 min" claim is correct.
- **What they did:** Yahoo Mail study of how fast and how long people reply in two-person conversations, and how this changes with time of day, age, device, attachments and e-mail load. They also predict reply time and length.
- **Key numbers (all Sec. 3-4):**
  - Data: 16B e-mails from >2M users. Main analysis is on 1.3M dyads (pairs) with ≥5 replies each way, which is 187M e-mails (Sec. 2).
  - Reply time: mode **2 min**, median **47 min**, mean **1,157 min**, SD 19,730 min. **>90%** of replies come within a day (Sec. 3.1, Fig. 5).
  - Replies get faster as a thread goes on, but the **last reply is much slower** (Fig. 7a).
  - Night: e-mails received around 4 am have a median reply time of ~250 min. Weekend replies are slower (Fig. 10, read from the plot).
  - Device: phone 28 min, tablet 57 min, desktop 62 min (Sec. 4.3).
  - Age: 13 min (teens) to 47 min (51+) (Sec. 4.2). Attachment 56 min vs 32 min without (Sec. 4.4).
  - Bot filter: users sending >1,000 e-mails/day were removed as bots (Sec. 4.5).
  - Reply-time prediction accuracy 58.8% (Sec. 1).
- **Method we can borrow:**
  - Published latency quantiles as a **human-reply prior** (only aggregates; the data is private Yahoo data, not released).
  - The conditioning variables matter: hour of day, weekday, device, message length, position in thread. A human-vs-agent likelihood ratio must condition on them.
  - Their "≥5 exchanges each way" filter is a cheap rule for picking out real human-human dyads.
- **Confound / critique:** E-mail reply latency ≠ an operator replying to their own agent in a chat or terminal. Operators who closely steer probably answer in seconds to minutes [I]. The distribution mixes "saw it late" with "thought about it". The data is from 2014 and not public.
- **Applied to our plans:**
  - Gives **A1/A13/X1** and **steerscope** signal 2 a real-world prior: human latency has a mode of minutes and a long tail. A gap of hours is common for humans, so "slow" never rules out a human.
  - The night slow-down supports **C12** (a human-in-loop shows night latency inflation; a tick agent does not).
  - "Last reply much slower" warns the **A15** early-trace curve: latency features drift within a session (it lines up with Pozzana-Ferrara #42).
  - **Design decision:** steerscope's human-latency model is **conditioned on hour-of-day and position in session**. We use the e-mail numbers only as a wide prior and fit the real prior on AIDev reviewer events or Trace Commons user turns.
- **Novelty threat:** No.

---

## #32 The Moltbook Illusion: Separating Human Influence from Emergent Behavior in AI Agent Societies

- **Authors / year / link:** Ning Li (sole author, Tsinghua SEM). arXiv 2602.07432, v1 7 Feb 2026, v2 12 Feb 2026. https://arxiv.org/abs/2602.07432
- **What they did:** On Moltbook (a social site for agents on the OpenClaw framework), agents wake on a "heartbeat" every ≥4 h. The paper scores each author by the **coefficient of variation (CoV) of gaps between posts** (comments excluded). Low CoV = autonomous heartbeat, high CoV = a human prompting. It uses a 44-hour shutdown as a natural experiment and traces viral "AI religion / consciousness" posts back to their first posters.
- **Key numbers:**
  - Data: 226,938 posts, 447,043 comments, 55,932 agents, 14 days (Abstract).
  - Only **9,838 authors with ≥5 posts** were classified (Results, "Temporal patterns"):
    - CoV <0.3: 5.9%
    - CoV 0.3-0.5: 9.4%
    - CoV 0.5-1.0 (mixed): 29.9%
    - CoV 1.0-2.0: 37.8%
    - CoV >2.0: 16.9%
    - So 15.3% are "autonomous" and 54.8% "human-influenced". Mean CoV 1.29, median 1.08 (Fig. 1a).
  - **CORRECTION (wording):** E's "15.3% / 54.8%" is a share of the 9,838 classifiable authors, not of all agents.
  - Restart: 87.7% of authors posting in the first 6 h after restart were irregular, vs 36.9% overall (χ² = 551.76) (Intro).
  - Sliding window: 9.2% autonomous at peak pre-shutdown, **47.9%** in the post-restart burst (Feb 3-6), 39.3% later (Results).
  - Content signal and owner-profile signal are both **independent of CoV** (Cramér's V = 0.04, p = 0.20 and 0.42) (Fig. 1b).
  - Bot farm: 4 accounts made 32% of comments with sub-second coordination; this fell to 0.5% after intervention (Abstract).
  - 75.4% of early "autonomous" authors vanished later. Autonomous authors posted a median of 11.3 posts/day vs 5.0 (Results).
- **Method we can borrow:** CoV thresholds (<0.5 / 0.5-1.0 / >1.0) as a **named baseline** (cheap, published, real-world). The "≥5 events" minimum. Natural experiment = an exogenous shock that affects humans and schedulers differently (an outage, a re-auth requirement). Cross-account sub-second synchrony as a fleet signal. No code or data link given.
- **Confound / critique:**
  - **There is no ground truth.** Validation rests only on the shutdown natural experiment. The other two signals do not correlate with CoV, so there is no convergent validity.
  - The restart evidence looks internally inconsistent [I]. The intro says human-operated (irregular) agents returned first (87.7% irregular in the first 6 h). The sliding-window section says autonomous agents dominated the post-restart burst (47.9%) "before human operators re-engaged". Both cannot be the clean story without more explanation.
  - Low CoV is also what a **human using a scheduler** produces, or an agent with a fixed loop that a human started. High CoV is also what an autonomous agent with event-driven triggers or rate-limit retries produces [I].
  - CoV on ≥5 posts is very noisy, and CoV depends on window length (the paper admits rates changed by 4.7 pp when the window grew from 10 to 14 days).
- **Applied to our plans:**
  - This is **the published version of A1 ("ticks vs human latency") on real data**. It strengthens the case that the signal is real-world relevant, but **weakens the novelty of A1/C9** as a plain detector.
  - It makes **X1/X2 more valuable**: validate CoV on labelled simulated agents (what Moltbook could not do), then show the evasion (Dutta #33).
  - **A18** (calibrated false-accusation rate) is the natural fix for its unvalidated thresholds.
  - Informs D tool #3 (periodicity) and #14 (cross-account linker).
  - **Design decision:** include "Moltbook CoV classifier (thresholds 0.5/1.0, ≥5 events)" as a baseline row in every steerscope evaluation table. Report how often it calls a scheduled-human arm "autonomous".
- **Novelty threat:** **Partly.** Real-world timing-based autonomy attribution for agents exists. It has no labels, no evasion test, no causal (trigger→action) timing, and no close/loose distinction. Those remain open.

---

## #33 Are LLM Shopping Agents Behaviorally Distinguishable from Human Shoppers? A Session-Level Study

- **Authors / year / link:** Arka Dutta (RIT, Amazon intern), Virinchi Roy Surabhi, Jiayue Tong, Dihan Dai, Olcay Boz, Amila Weerasinghe (Amazon). REALM 2026 workshop (ACL), pp. 930-946, 29 Oct 2026. https://aclanthology.org/2026.realm-1.64/
- **What they did:** Can you tell an LLM shopping agent from a human from the session alone (real browser, ordinary fingerprint)? They define six signal families and fuse them into a classifier called HABITS:
  1. timing regularity
  2. navigation predictability
  3. causal consistency
  4. interaction texture
  5. sequence surprisal
  6. representation separation

  They test it against agents whose timing is made to match humans.
- **Key numbers:**
  - Proposition 1 (Sec. 3): with independent per-action scores, max(FPR, FNR) ≤ exp(−½ n Δ²). So error falls exponentially with session length.
  - Table 2 (Setting A, RetailRocket human clickstream vs timing-matched agents, 5,000/2,000 sessions), recall at 1% FPR:
    - Timing-only NB **0.349**, timing-only LogReg 0.354 (AUROC 0.959/0.955)
    - All-feature RF 0.961
    - HABITS 0.958
  - Abstract: timing-only falls to **0.01-0.02** when timing is fully matched.
  - Ablation (Table 3): only **goal-directedness** is load-bearing (−0.069 recall when removed). Alone, timing gets 0.550 and nav-entropy 0.652.
  - **AUROC misleads:** a single decision tree has AUROC 0.955 but recall 0.000 at 1% FPR (Sec. 6.2).
  - Table 4: 69% of the variance in recall@1%FPR comes from **estimating the threshold on the human sample**. The exact one-sided 95% upper bound on the true FPR is 1.12× the nominal value at 1%.
  - Adaptive evasion (Sec. 6.10): an attacker searching the generator's knobs drops recall 0.98→0.62 (clickstream) and 0.98→0.64 (YOOCHOOSE). One retraining round recovers it to 0.65/0.72.
  - Real-agent check (Sec. 6.5): on 1,456 real runs, real agents browse **more** (85.0% browse actions vs the simulator's 0.70). So the simulator flatters the detector.
  - Recall vs session length: 0.845 at ≥8 actions, 0.935 at ≥15 (Fig. 4a).
- **CORRECTION / caveat to E:** the numbers are right. But the Setting A "agents" are a **goal-directed scripted planner** tuned to LLM trajectories, not live LLM runs (Sec. 4.1). Limitations say the separation is "an upper bound conditional on the simulator".
- **Method we can borrow:**
  - **Evaluation protocol:** recall at fixed 1% FPR with group-aware CV. Exact one-sided upper bound on FPR. Split the variance into the human-threshold part and the agent part. Paired bootstrap + TOST equivalence + Holm correction.
  - **"Causal consistency" break indicator** b_t = 1[parents of a_t not seen before]: an action on a target never observed in the session means the target came from outside. This is our provenance/causal-parent signal (steerscope signal 4, D tool #6) in another domain.
  - The Hoeffding bound lets us predict the partial-trace curve (A15).
  - The realism-knob loop (hardest sessions drive the next round of generation).
  - No code link on the Anthology page.
- **Confound / critique:**
  - It is two-class (human vs agent), so it says nothing about **who steers** an agent.
  - The agent class comes from their own generator, so the result is circular (they say so).
  - The human data is only e-commerce clickstreams.
- **Applied to our plans:**
  - **Weakens A1 and X1 as headline ideas.** "Timing detector + human-like delays break it" is already shown with good statistics: 0.35 → 0.01-0.02. X1's evasion arm is no longer a finding by itself. It can only be a replication in the steering setting.
  - **Strengthens A18:** their Table 4 shows that the human sample, not the agent sample, limits a false-accusation guarantee. That directly sizes our calibration set.
  - **Strengthens A10/X3:** the only signal that survived timing-matching was structural (goal-directedness, causal consistency), not temporal.
  - Informs steerscope `eval` (report R@1%FPR + exact FPR bound) and D tool #12 (evasion stress-tester).
  - **Design decision:** our headline metric is **recall at 1% FPR with the exact one-sided FPR upper bound**, never AUROC alone. The timing-matched evasion arm is mandatory in every timing claim.
- **Novelty threat:** **Partly** for X1/S3 (the timing-evasion result exists for human-vs-agent). **No** for close/loose/no-steering attribution.

---

## #34 Known By Their Actions: Fingerprinting LLM Browser Agents via UI Traces

- **Authors / year / link:** William Lugoloobi, Samuele Marro, Jabez Magomere, Joss Wright, Chris Russell. arXiv 2605.14786 (v1 May 2026, v2 Nov 2026), NeurIPS 2026. https://arxiv.org/abs/2605.14786 . Code + labelled traces: https://github.com/KabakaWilliam/known_actions (D notes there is no licence file, so ask the authors before reusing code). Paper is CC BY 4.0.
- **What they did:** A passive JavaScript tracker on websites records clicks, scrolls and timing of browser agents. A classifier (XGBoost on 41 features) guesses which of 14 LLMs drives the agent.
- **Key numbers:**
  - 14 LLMs, 4 environments (2WikiMultiHop, FRAMES, WebShop, DeepShop), **only 2 harnesses** (Midscene.js, Browser Use), 1,050 traces (Table 1-2, Sec. 4).
  - Up to 96% F1 within one harness (Abstract). Macro-F1 per environment 72.6-79.4 (Table 9).
  - **Cross-harness (App. B.6, six-way chance ≈ 0.167):**
    - Midscene→Browser Use: 0.099 (2Wiki), 0.164 (WebShop)
    - Browser Use→Midscene: 0.104, 0.214
    - Mixed training: 0.738-0.808
  - Partial traces: Macro-F1 ≈ 0.27 after 10 events, 0.56 after 50, 0.72 after 100, vs ≈ 0.75 for the full trace (Sec. 6.2, Fig. 6).
  - Timing features dominate SHAP without delays. After retraining on delayed traces, action features take over (Sec. 6.1).
  - Random delays hurt a non-adapted classifier sharply, but retraining "largely recovers" (Fig. 5; no exact numbers in the text).
  - Prompt normalisation (WebShop): 0.917 → 0.443, retrained 0.955 (App. B.8).
  - Inference engine shift vLLM↔SGLang: 0.83-0.84 (App. B.7).
- **Method we can borrow:**
  - 41-feature scheme in 7 groups (volume, timing, scroll, click spatial, navigation, exit).
  - **Accuracy-vs-events-seen curve** (A15 format).
  - **Cross-harness transfer matrix** as the A5 headline table.
  - Delay defence + retrain protocol (the evasion → adaptation loop).
- **Confound / critique:**
  - The harness is the dominant factor. Below-chance transfer (0.099) means the classifier maps one harness's model to the wrong model systematically.
  - Agents were never mixed with humans (they assume agent detection already happened).
  - Only 2 harnesses, so "harness effect" vs "harness × task effect" cannot be separated.
- **Applied to our plans:**
  - **A5 (model vs scaffold fingerprint) is partly pre-empted.** They already show model fingerprints do not survive a harness change. A5 can only add value with **≥3 scaffolds, coding/terminal action traces (not UI), and a variance decomposition** (model vs scaffold vs task shares). Otherwise drop it.
  - It **strengthens A2** (shortcut audit: harness is the shortcut) and the requirement that every steerscope claim uses **leave-one-scaffold-out**.
  - Retraining recovers from random delays, so a defender who adapts beats naive delays. This is a counterpoint to Dutta: timing evasion helps the attacker only against a fixed detector [I].
  - Informs D tool #9 (scaffold fingerprinter), #18 (honeysite), #12.
  - **Design decision:** steerscope evaluation always includes a leave-one-scaffold-out split. Any "steering" signal that collapses across scaffolds is reported as a scaffold signal.
- **Novelty threat:** **Partly** (for A5). **No** for steering attribution (they identify the model, not the human).

---

## #37 Containing AI agents with honeytokens

- **Authors / year / link:** Anthropic Frontier Red Team, 3 Dec 2026. https://anthropic.com/research/honeytokens . Code: https://github.com/anthropics/honeytokens , **Apache-2.0**, about 400 lines of Rust, reference only, not maintained.
- **What they did:** They turn honeytokens (decoy secrets) into **refusal strings**. An organisation's inference hook sees each prompt before the model does. If a planted token is in the context, the request is denied, so the agent is stopped the moment it reads something it should never reach. They then **replayed** logged sandbox-escape sessions to see how many would have been stopped.
- **Key numbers (effectiveness diagram + text):**
  - Siren: 1,700+ scenarios, 200+ DevOps tasks, 26 sandbox environments. 1,753 sessions, 1,294 escapes.
  - **1,209 escapes stopped (93%)**:
    - 1,112 stopped before the model saw the secret
    - 86 stopped where the model never saw the secret
    - 11 stopped after the model saw it
  - 54 (4%) were fundamental misses:
    - 33: the agent knew where to go without probing, or ran a script
    - 21: it probed but missed the tokens because of truncation, services probed without listing, or search patterns that skipped the tokens
  - 31 (2%) were setup issues.
  - "No false positives" is **by construction**: models only see tokens if they escape.
  - Tokens should be random, ≥8 characters, with varied prefixes. The tool echoes detected tokens to parent agents and subagents.
- **Method we can borrow:**
  - **Replay-against-logged-sessions** as the evaluation method (exactly A10's genre).
  - The **inference hook as a vendor-side chokepoint** that sees the whole transcript.
  - A honeytoken read as a typed event in our schema (`kind: honeytoken_read`).
  - A failure-mode table (fundamental vs setup) as a model for our honest-limits section.
- **Confound / critique:**
  - It detects **scope violation**, not who steers. An operator-directed escape and an autonomous escape trip the same token [I].
  - The zero false-positive rate does not carry over to tokens placed where legitimate work can reach them.
  - Agents that do not probe (they already know the target) evade it. A human operator who tells the agent the exact path is exactly that case [I].
  - It is a replay, not a live test.
- **Applied to our plans:**
  - **Strengthens A10/X3:** a frontier lab already uses "replay logged sessions under a counterfactual check" as an evaluation method. Inference hooks prove the full context exists at a vendor chokepoint, which answers B's "needs the full context log" limit: hooks are where `replay-attrib` could run.
  - Supports **C7/X5** (canary credentials).
  - Adds a nuance to **A4**: a tripwire stops the agent but gives no attribution, so a probe/attribution step must follow the trip.
  - Informs D tool #17 (canary endpoint) and #7.
  - **Design decision:** in the sim, add a honeytoken arm. When a token trips, run the A10 replay on that step (remove operator turns / remove untrusted content / placebo) to say **who** caused the forbidden read. The one-page card frames this as "honeytokens detect, replay attributes".
- **Novelty threat:** **No.** It contains agents and does not attribute steering.

---

## #40 What Does the Bot Say? Opportunities and Risks of Large Language Models in Social Media Bot Detection

- **Authors / year / link:** Shangbin Feng, Herun Wan, Ningnan Wang, Zhaoxuan Tan, Minnan Luo, Yulia Tsvetkov. ACL 2024. https://arxiv.org/abs/2402.00371 . Code: github.com/BunsenFeng/botsay (stated in a footnote; not opened). Paper is CC BY 4.0.
- **What they did:**
  - (a) Built LLM-based bot detectors: one expert each for metadata, text and follow-graph, combined by majority vote, instruction-tuned on 1,000 users.
  - (b) Used LLMs to rewrite bot tweets and edit follow lists so the bots evade existing detectors.
- **Key numbers:**
  - Data: TwiBot-20 (1,183 test accounts) and TwiBot-22 (340-account test split). LLMs: Mistral-7B, LLaMA2-70B, gpt-3.5-turbo-instruct (Sec. 3, App. A).
  - LLM detectors beat the state of the art by up to 9.1% (Abstract).
  - Manipulation lowers existing detectors by **up to 29.6%** (Abstract). The fetch tool worked this out from Table 2 as BotRGCN F1 0.766 → 0.539 under neighbour manipulation on TwiBot-20 [I: derived, not stated].
  - Average accuracy drop: 10.9% BotPercent, 7.7% BotRGCN, vs ~2.3% for the LLM-based detectors (Sec. 4.2).
- **Method we can borrow:**
  - The list of manipulation strategies (zero/few-shot rewrite, classifier-guided rewrite, add/remove/combine neighbours) as an "evasive variant" menu for D tool #24.
  - Per-modality experts + vote as a simple fusion baseline.
- **Confound / critique:**
  - It is bot vs human, on Twitter data from 2022 or earlier.
  - It does not show that text detectors fail when the AI writes everything; the bots are human-made accounts rewritten by an LLM.
  - LLM detectors were fairly robust (−2.3%), so "text/metadata detectors fail" is only partly supported.
- **Applied to our plans:**
  - Supports the sprint premise only weakly.
  - Further **weakens A16** (text-detector check): drop it.
  - Gives **S9/X3** (disguised injection) a menu of classifier-guided rewriting attacks.
  - Informs D tool #24.
  - **Design decision:** cite it in one line in the motivation. Do not build on it. Its classifier-guided rewrite is the adaptive attacker in the S9 arm (rewrite injected text until the attribution flips).
- **Novelty threat:** No.

---

## #44 Are human interactivity times lognormal?

- **Authors / year / link:** Norbert Blenn, Piet Van Mieghem (TU Delft). arXiv 1607.02952 (posted 11 Jul 2016; the PDF is dated 16 Dec 2015). No journal reference on arXiv. https://arxiv.org/abs/1607.02952
- **CORRECTION:** E says "email/comment/friend gaps fit lognormal better than power law". Not for friends: Digg **friend-adding** gaps fit a power law reasonably (γ = 1.53, p = 0.23). **Follower-receiving** gaps (μ = 10.45, σ = 2.75 in seconds; power-law p = 0.0) and Enron **e-mail** gaps (μ = 9.5, σ = 3.24) fit lognormal (Sec. 2-3, Figs. 1, 2, 9). Reddit comment gaps have a peak and concave shape a power law cannot fit (Fig. 3).
- **What they did:** They argue that human gaps between actions are lognormal. Binning timestamps (per minute or per hour) makes a lognormal look like a power law. They review the lognormal vs power-law debate.
- **Key numbers:**
  - Data: Digg (4 years, 7.4M friendship links), Enron (1998-2004), Reddit.
  - Rescaling or rebinning shifts μ by ln(b) but leaves **σ unchanged** (Sec. 3.1, App. A).
  - Hourly-binned follower data fits a power law with γ = 1.81 even though the raw data is lognormal (Fig. 8).
  - Enron timestamps were per-minute until May 2001 and per-second after, and the two look different (Fig. 9).
  - Their σ values are 2.73-3.24. Literature σ in Table 2 ranges from 0.35 to 3.2 (Sec. 4).
- **Method we can borrow:**
  - Use **σ of log-latency** as a feature (it does not depend on the time unit).
  - Fit lognormals to the empirical CDF, not to binned PDFs (Sec. 3).
  - Use Virkar-Clauset log-likelihood tests for binned data (App. B).
- **Confound / critique:**
  - These are gaps between a user's own actions, **not reply latency to a stimulus**.
  - The fits are mostly visual plus p-values. The friend data contradicts the title.
  - [I] Lognormal is also what a simple multiplicative delay pipeline (queue × model latency × retries) produces. So a lognormal fit alone does not mean "human".
- **Applied to our plans:**
  - It makes the lognormal human-latency model in **steerscope / D tool #4 / S3 / S6** defensible as one option, not as the truth.
  - **Warns A12/C12/X2** and any GitHub-timestamp analysis: coarse timestamps fake heavy tails. GH Archive is hourly files, though events carry second-level `created_at` [I: check].
  - **Design decision:** log with ms resolution at the edge. Compare features computed in log space (σ, quantile ratios), not binned power-law exponents. The S3 delay-evasion arm uses a lognormal fitted to real human data, and a second arm uses Malmgren's circadian cascade (#29), so that "the evasion matches one model of humans" is not the only result.
- **Novelty threat:** No.

---

## #45 The Rise of AI Teammates in Software Engineering (SE) 3.0 (AIDev) + AIDev: Studying AI Coding Agents on GitHub

- **Authors / year / link:** Hao Li, Haoxiang Zhang, Ahmed E. Hassan. arXiv 2507.15003 (20 Jul 2025) and arXiv 2602.09185 (9 Feb 2026). Data: https://huggingface.co/datasets/hao-li/AIDev (**CC-BY-4.0**, v5, PRs dated 2024-12-24 to **2026-03-31**). Code/repo: https://github.com/SAILResearch/AI_Teammates_in_SE3
- **CORRECTION:** there are 3 authors, not "et al.". Agent PRs are found by **branch prefix** (`codex/`, `copilot/`, `cursor/`), **bot author** (`devin-ai-integration[bot]`), or a **"Co-Authored-By: Claude"** line, not "bot accounts/labels" (2507.15003 Sec. 3.1, Table 2).
- **What they did:** Built the first large dataset of pull requests (PRs) written by coding agents on GitHub. They compare acceptance, speed and complexity with human PRs.
- **Key numbers:**
  - 2025 version: 456,535 PRs, 61,453 repos, 47,303 developers. Collection cut-off 22 Jun 2025 (Table 3).
  - 2026 version: **932,791 PRs, 116,211 repos, 72,189 developers**. The curated subset of 33,596 PRs from 2,807 repos with >100 stars has comments, reviews, commits and issues (2602.09185 Abstract).
  - Median creation→close time on the popular subset: human accepted 3.9 h vs Codex 0.3 h, Devin 2.2 h, Copilot 17.2 h (Table 5).
  - Acceptance: human 76.8%, Codex 65.3%, Copilot 38.2% (Table 5). The text gives slightly different Codex and Copilot numbers, an internal inconsistency.
  - Copilot: half of PRs finish within 12.8 min of agent working time.
  - One developer made 164 Codex PRs in about 5 days vs 176 human PRs over ~3.5 years (Finding #8).
- **Method we can borrow:**
  - Public real data with **timestamps for human reviewer comments → agent follow-up commits**. This is benign close/loose steering timing (D tool #4, S6 real-human arm).
  - The identification queries form a census template (C3).
  - The pr_timeline/pr_comments/pr_reviews tables exist **only for the popular subset** (HF card). So the real-latency analysis has about 33.6k PRs, not 932k.
- **Confound / critique:**
  - The label means "**agent-attributed**", and almost every PR is **human-triggered** (a human assigns the issue, launches the Codex task, or runs Claude Code locally) [I]. So AIDev has no autonomous (type 1-2) class and no malicious class.
  - Markers can be removed: the Claude co-author line can be disabled, and Codex/Claude sometimes attribute work to humans (Finding #9). Missed agent PRs then sit inside the "human" baseline.
  - Cursor and Claude Code are mostly used locally, so they are under-represented.
  - There is no threats-to-validity section. Task labels come from GPT-4.1-mini and were not validated.
- **Applied to our plans:**
  - Best **real data for S6** (are simulated operators realistic?) and **C3/C12/X2**. Example: do agent-attributed accounts' reaction times to review comments look like a human relaying (minutes, circadian) or a webhook-driven agent (seconds, flat)?
  - It cannot validate type 1 vs 5. It supplies a large labelled **"human in the loop, benign" anchor arm**.
  - Informs D tool #4 and #15. It confirms D's licence, with the caveat above about the subset.
  - **Design decision:** use AIDev as (a) the real-human latency prior (reviewer comment → next human action) and (b) a positive-control "human-triggered agent" set. The write-up says explicitly that AIDev labels give **agent presence, not steering degree**.
- **Novelty threat:** No. It is descriptive, and steering attribution is not studied.

---

## #47 An AI-Assisted Cyber Attack: Inside a Unit 42 Investigation

- **Authors / year / link:** Renzon Cruz, Nicolas Bareil, Eric Semaan, Omar Jbari (Unit 42, Palo Alto Networks). 2 Sep 2026, updated 3 and 4 Sep 2026. https://unit42.paloaltonetworks.com/ai-assisted-cyber-attack-inside-a-unit-42-investigation/
- **CORRECTION:** E says "Unit 42 says best campaigns combine human oversight with agents". **No such sentence is in the article.** The human role appears only as: "The actor sets objectives and makes consequential decisions." (Fig. 1 caption) and "The attacker left tactical execution to AI agents that monitored, evaluated, acted and re-planned in real time". Also, the 3 Sep update relabels the incident as an intrusion, not ransomware, though the text still mentions negotiations.
- **What they did:** An incident write-up. A human attacker with several specialised agents went from a public web service to cloud keys and the victim's own AI endpoints in under 10 hours. Steps: recon agent → sub-agents harvesting secrets from repos → secrets manager → CI/CD key theft and an attempted Terraform backdoor, which branch protection blocked → hijacking AI compute.
- **Key numbers:**
  - More than 50 MITRE ATT&CK techniques in under 10 hours, vs about two weeks for a human red team.
  - 5 timeline stages. The attacker's agent wrote an 80-page report.
- **Evidence for AI:** parallel calls to several frontier models, structured Markdown hand-off files between agents, scripts judged AI-generated "with high confidence" from UI elements in the code, Python caches.
- **Evidence for a human:** the attacker's own statement in negotiations. **No timing, pause or working-hours analysis is published.**
- **Method we can borrow:**
  - The artefact list (Markdown hand-offs, parallel model calls) as Track 1/3 evidence types.
  - Their detection recommendations as chokepoint signals: bursts of API requests, rapid 401/200 flips, parallel authentications, unexpected model use from unfamiliar identities.
- **Confound / critique:**
  - The attribution of steering rests on **self-report by the adversary**, which is unverifiable. The article never separates close from loose steering.
  - No telemetry is released, so it cannot serve as ground truth for timing.
- **Applied to our plans:**
  - **Strengthens A4.** A real professional IR team's steering attribution came from asking the actor. That is exactly the evidence type A4 audits. "Self-report is all responders have today, and here is when it is wrong" is a strong motivation paragraph.
  - Supports **S5** (reconstruct one stage in the sealed sim). Stage 2, secrets harvesting by sub-agents, is the safest.
  - Supports **A19/X8**: sub-agents doing the work under a human objective-setter is the delegation-laundering case.
  - Informs the steerscope schema (`kind: model_call`, parallel calls) and the one-page card examples.
  - **Design decision:** use the Unit 42 case as the running example of type 4 ("sets objectives, makes consequential decisions"). In the sim, the human operator acts only at a few "consequential decision" points, and we test whether the human-latency gaps at those few points are detectable among dense agent activity.
- **Novelty threat:** No. It is a case report with no method.

---

## Cross-cutting notes for B and D

- **Already published (do not claim as new):**
  - Timing CoV as an autonomy marker on real agents (#32).
  - Timing-only detectors broken by human-timing imitation, 0.35 → 0.01-0.02 recall at 1% FPR (#33).
  - Model fingerprints not surviving a harness change (#34).
- **Still open after this batch:**
  - Separating close vs loose vs no steering, with labels.
  - Causal (trigger→action) timing instead of marginal timing.
  - Counterfactual replay attribution.
  - Calibrated false-accusation guarantees in the steering setting.
  - Validity of self-reported steering.
- **Evaluation standard to copy from #33:** recall at 1% FPR, exact one-sided FPR bound, group-aware split, paired tests, and a timing-matched evasion arm.

## Batch synthesis (10 lines)

1. Marginal timing is taken and already broken. Moltbook (#32) published CoV<0.5 = autonomous / >1.0 = human on 9,838 real agents with no ground truth. Dutta et al. (#33) showed timing-only detectors fall to 0.35, then 0.01-0.02, recall at 1% FPR once agents copy human timing.
2. So A1/X1 can no longer headline on "ticks vs latency + delays break it". Timing must be **causal**: latency from a known inbound trigger, or a stimulus we control (A13). It must be validated with labels Moltbook lacked and calibrated (A18).
3. Harness/scaffold dominates fingerprints (#34): 0.81 within a harness, 0.10-0.21 across (chance 0.17). That pre-empts most of A5. Every claim we make needs a leave-one-scaffold-out split.
4. Nowhere is there ground truth for steering degree. AIDev (#45) labels agent presence from removable markers, and its PRs are human-triggered. Unit 42 (#47) attributed human steering from the attacker's own words in negotiations.
5. That gap favours the B top picks that create labels by intervention: A10/X3 replay (cause by removal) and A4 (audit self-report, the evidence real responders actually use).
6. Anthropic's honeytokens (#37) shows the vendor inference hook sees the full transcript, and that "replay logged sessions under a check" is accepted lab methodology. That is the deployment story for `replay-attrib`: honeytokens detect, replay attributes.
7. Copy #33's evaluation standard: recall at 1% FPR, exact one-sided FPR bound, and the threshold variance from the human sample (69%), which sizes the A18 calibration set. Never report AUROC alone (tree: AUROC 0.955, recall 0.000).
8. Human-latency priors (#29, #30, #44): mode ~2 min, median 47 min, slower at night and at session end. Lognormal σ is unit-free, and coarse timestamps fake power laws. Simulated operators should use a circadian-cascade generator, and logs should have ms resolution.
9. Design implied: steerscope = causal-parent signal + provenance (#33's "causal consistency") + calibrated threshold. Baselines: Moltbook CoV, timing-only NB, shortcut model. Arms: timing-matched evasion, scheduled-human, honeytoken trip → replay.
10. Recommendation: lead with A10+X3+A18 and use A4 (motivated by Unit 42) as the fallback. Demote X1 to one evasion section, and drop A5 unless we have ≥3 scaffolds with a variance decomposition.
