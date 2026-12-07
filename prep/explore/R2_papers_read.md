# R2: papers read (batch 2: rows #12, 14, 15, 17, 18, 20, 23, 24, 26, 28 of E_paper_list)

Read 2026-12-07. Every paper below was opened (full PDF/HTML unless noted). Numbers carry their location in the paper. "[corr]" marks a correction to E_paper_list. Nothing was run or installed.

---

## #12. A Bot Identification Model and Tool Based on GitHub Activity Sequences (BIMBAS / RABBIT)
- **Authors / year / link:** Natarajan Chidambaram, Alexandre Decan, Tom Mens (U. Mons). Journal of Systems and Software, 2025 (accepted 18 Nov 2024; also SANER 2025 journal-first). Preprint read: https://orbi.umons.ac.be/bitstream/20.500.12907/50023/1/preprint.pdf. Volume "221" in E list **not verified** (search did not show it).
- **What they did:** Built a hand-labelled set of 2,150 active GitHub contributors (1,035 bots, 1,115 humans), turned each one's last ≤300 public events (90 days) into 24 activity types, computed 45 count and timing features, picked Gradient Boosting, and shipped it as the RABBIT CLI.
- **Key numbers:**
  - Dataset: 1,035 bots (242 Apps + 793 bot accounts) / 1,115 humans; labelling Cohen's κ = 0.91 (Sec 3, Sec 7).
  - Test set (860 unseen contributors) weighted P = R = F1 = **0.899**; bots F1 0.897, humans F1 0.901 (Table 7). [corr] E list says "F1 ~0.91": the 0.932 weighted F1 / AUC 0.970 are the 10-fold CV numbers on the training set (Table 6), not the test set.
  - Name heuristic baseline (NBH) F1 0.761; BotHunter 0.950 but drops to 0.797 recall without the "bot"-in-name features (Table 7, Sec 5.4). 67.1% of bots have "bot" in the name (Sec 7).
  - Top features (Table 8): number of activity types (bots 4 vs humans 10), number of repo owners, **median time between consecutive activities of different types (bots 0.003 h vs humans 0.125 h)**, activities per type.
  - Error rate vs history length (Fig 3): 25% misclassified with 8 activities, 16% with 25, ≤10% from 107 activities.
  - Cost (Table 9): 2,426 API queries, 22 min, 112 MB for 860 accounts; ≤3 API queries per account; ~1,772 accounts per hourly rate limit. [corr] E list "<1,500 API calls" is not what the paper says.
- **Borrow:** the DCAT feature (time to switch activity type) and Gini/IQR aggregations of inter-activity times; the "Unknown if fewer than 5 events" abstain rule; confidence = |p − 0.5| × 2; accuracy-vs-number-of-events curve (Fig 3) as the template for our "earliest alert" curve; the "remove the name feature" ablation as a shortcut-control pattern. Code: RABBIT, Apache-2.0 (Sec 6.1), https://github.com/natarajan-chidambaram/rabbit; replication package https://github.com/natarajan-chidambaram/BIMBAS_RABBIT_replication_package.
- **Confound / critique:** Binary bot vs human only; ground truth is "account type", not "who steers". Authors flag **mixed accounts** (human + automation on one login) as an unhandled threat (Sec 7): that is exactly our type 3-5 case. Mirroring bots that replay human activity are misclassified as humans (Sec 5.6): human-triggered automation inherits human timing. Public events only.
- **Applied to our plans:** Strengthens C3/C12 (GitHub census, sleep-gap) as a baseline to beat: run RABBIT on agent-PR accounts and show it calls LLM-agent accounts "human" or "bot" without saying who steers. Informs D tool #15 (census) and #5 (shortcut audit). Weakly supports X1 (timing features matter, but here they mix with count features). **Design decision:** report our detector next to RABBIT on the same accounts, and report error vs number of events seen.
- **Novelty threat:** No. It separates bots from humans, not steering levels, and pre-dates LLM coding agents.

## #14. Detecting and Analyzing Automated Activity on Twitter
- **Authors / year / link:** Chao Michael Zhang, Vern Paxson. PAM 2011, LNCS pp. 102-111. Springer page is paywalled; full text read at https://www.icir.org/vern/papers/pam11.autotwit.pdf.
- **What they did:** Tested whether an account's tweet times are uniform over second-of-minute and minute-of-hour with Pearson's χ². Too uneven (cron-like) **or too even** (drifting delay loops) means automation. Timestamps only.
- **Key numbers:**
  - Threshold: two-sided p < 0.001 or p > 0.999; separate tests for second-of-minute and minute-of-hour, failing either means automated (Sec 3).
  - ≥30 tweets needed; 60 bins with 300 tweets, 6 bins with fewer (Sec 3).
  - 106,573 accounts evaluated (Apr 2010, ≤300 tweets each) (Sec 2). Initial 18,147 accounts: 975 failed seconds-low, 15 seconds-high; 2,599 minutes-low, 76 minutes-high (Sec 4).
  - **16%** of testable public-timeline accounts automated; **11%** of browser-only accounts were automated and spoofed the source (abstract); 14% of tweets automated; verified 6.9%, trending 4.7% (Table 1, Sec 5). The E list's 11% is correct.
  - No ground truth: validation was manual inspection. No human account failed the **seconds** test; all false positives seen failed only on **minutes** (e.g. one TV host posting before each show) (Sec 4).
- **Borrow:** the second-of-minute χ² test as a 10-line, zero-training "tick" statistic (seconds are robust; minutes-of-hour gives human false positives); the two-sided "too uniform" check; per-source split ("examine each source's times separately to find hybrid and hijacked accounts", Sec 5). No code released.
- **Confound / critique:** (1) **"Copycat automation" (Sec 4): an automated account triggered by an RSS feed takes the feed's timing.** For us: an agent triggered by a human message inherits human timing, and an agent hijacked by content inherits the content's timing. Output timestamps alone cannot separate "human acts" from "agent reacts to human". (2) Evasion is trivial: exponential inter-arrivals or copying an organic account's timing (Sec 4). (3) Hybrid accounts are missed at α = 0.001.
- **Applied to our plans:** Strengthens A1/X1 only if timing is measured **relative to the inbound stimulus**: the copycat point is the argument for stimulus-locked latency over raw periodicity. Supports X1's evasion arm (the paper names the evasion itself). Informs D tool #3 (add the seconds-of-minute χ² next to Lomb-Scargle) and #12 (exponential-jitter evasion). **Design decision:** our tick detector uses the second-of-minute χ² with p < 0.001 as the cheap baseline, and the headline is that it fails on stimulus-triggered (type 4/5) agents, motivating trigger-relative timing.
- **Novelty threat:** No. It is the classic ancestor of the "scheduled tick" idea; cite it as prior art for the tick half of causal timing.

## #15. Measurement and Classification of Humans and Bots in Internet Chat
- **Authors / year / link:** Steven Gianvecchio, Mengjun Xie, Zhenyu Wu, Haining Wang (William & Mary). USENIX Security 2008, https://www.usenix.org/legacy/event/sec08/tech/full_papers/gianvecchio/gianvecchio_html/index.html. [corr] The 2008 title is "Measurement and Classification of Humans and Bots in Internet Chat". The E-list title is presumably the 2011 ToN journal version, which I did not open.
- **What they did:** Logged Yahoo! chat for months, hand-labelled humans and 14 bot types, and built (a) an entropy classifier on inter-message delay and message size and (b) a text Bayesian classifier, then combined them.
- **Key numbers:**
  - Data: 1,440 h of logs, 147 logs, 21 rooms, Aug-Nov 2007; 342,696 human and 87,049 bot messages; bot classes periodic, random, responder, replay (Sec 3, 5.1).
  - Corrected conditional entropy (CCE) with Q = 5 bins; plain entropy with Q = 256, m = 1; threshold at about the 1st percentile of human scores (target FPR 0.01); **100 messages** per decision vs 25 for the text classifier (Sec 4.1, 5.1).
  - Entropy overall: 17/1,713 human false positives; periodic and replay bots 100% caught on delay (Table 2).
  - **Responder bots (reply when a human speaks): only 1/30 (EN) and 4/30 (CCE) caught on inter-message delay**; message-size CCE caught 30/30 (Table 2, Sec 5.2.1).
  - Text ML alone degrades on new bots (Nov periodic 27%, replay 3%); the entropy-trained ML catches all with 1/1,713 FPs (Table 3).
- **Borrow:** the CCE entropy-rate statistic on inter-event delays (handles unseen bots better than supervised ML); threshold set at a fixed human percentile, i.e. a fixed FPR (feeds A18); "entropy labels train a fast classifier" (EntML) as a self-training trick. No code.
- **Confound / critique:** **Responder bots defeat delay entropy**: when the bot's timing is driven by humans, delay statistics look human. That is the same "copycat" failure as #14, and exactly our type 4/5 case (agent replying to its operator). Labels were subjective; one network; no adaptive attacker tested.
- **Applied to our plans:** Strengthens X1 and A1 only with stimulus conditioning (measure delay from trigger to action, not between outputs). Weakens any plain "entropy of agent output timing" detector. Informs D tool #2 (causal-timing analyser should compute entropy on trigger→action latencies) and #5. **Design decision:** include a "responder" control arm: an autonomous agent that reacts to non-human inbound events (webhooks, other bots). If our detector calls it "human-steered", the detector is measuring reactivity, not a human.
- **Novelty threat:** No (pre-LLM chat bots), but it pre-empts any claim that timing entropy is new.

## #17. Simplistic Collection and Labeling Practices Limit the Utility of Benchmark Datasets for Twitter Bot Detection
- **Authors / year / link:** Chris Hays, Zachary Schutzman, Manish Raghavan, Erin Walk, Philipp Zimmer. WWW '23 (arXiv lists DOI 10.1145/3543507.3583214), https://arxiv.org/abs/2301.07015 (v2, 1 May 2023).
- **What they did:** Took 11 widely used bot benchmarks and showed that depth ≤4 decision trees nearly match state-of-the-art, often on one silly feature, and that classifiers do not transfer across datasets. The scores reflect how each dataset was collected, not bot vs human.
- **Key numbers:**
  - Shallow-tree accuracy within 10 points of SOTA on every dataset except rtbust-2019, within 5 on all but gilani-2017 and caverlee-2011 (Table 2).
  - cresci-2017: depth-1 tree on "ever tweeted 'earthquake'" gives 0.98 accuracy (Fig 1); twibot-2020: depth 1 on "verified" gives 0.82; caverlee-2011 split by account-creation date (collection window).
  - Leave-one-dataset-out balanced accuracy mostly near chance: twibot-2020 0.55, feedback 0.56, rtbust 0.53, gilani 0.52 (Table 4); single-dataset cross tests mostly 0.42-0.60 (Table 3).
  - Shallow trees can even tell **which dataset** an account came from (spammers 0.97 accuracy over 7 sets) (Table 6).
- **Borrow:** the protocol as is. (1) Shallow-tree shortcut baseline (depth ≤4, pick the shallowest within 2.5% of best) reported next to every score. (2) Leave-one-dataset/scenario-out as the headline. (3) "Predict the source dataset" test: if a tree can tell which scenario or generator a trace came from, labels are confounded. No code released.
- **Confound / critique:** Applies directly to any simulated six-actor set we build: if each actor type comes from a different script or prompt, a depth-1 tree on log length, tool name or prompt wording will "attribute" perfectly.
- **Applied to our plans:** Strengthens S10/S6/A5 and the shortcut-baseline control in every B row. Directly informs D tool #5 (shortcut-baseline audit) and #28 (benchmark format with shortcut scores per split). Weakens any X1/A1 result reported only in-distribution. **Design decision:** every reported number gets three columns: our method, depth-≤4 tree on trivial features, leave-one-scenario-out. Also add a "which generator made this trace?" check.
- **Novelty threat:** No (Twitter, not agents). It is ammunition for our method section.

## #18. The False Positive Problem of Automatic Bot Detection in Social Science Research
- **Authors / year / link:** Adrian Rauchfleisch, Jonas Kaiser. PLOS ONE 15(10), 2020, doi 10.1371/journal.pone.0241045. The PMC link was blocked by a browser check, so I read the journals.plos.org copy.
- **What they did:** Queried Botometer v3 daily for three months on 4,134 known-human (politicians) and known-bot accounts in English and German, then measured precision and recall at realistic base rates and how often scores crossed thresholds over time.
- **Key numbers:**
  - 374,724 scores, daily from 3 Mar to 2 Jun 2019 (Methods).
  - ROC-AUC 0.85 on all data vs 0.94 claimed by the tool's authors; German politicians vs German bots 0.76 (RQ1).
  - At a 15% bot base rate and threshold 0.76: precision 0.59, recall 0.2; German: precision 0.24, recall 0.1 (RQ2, Fig 4). At CAP 0.25: precision 0.55 / recall 0.29 (Fig 5).
  - Share of accounts that crossed the 0.76 threshold at least once in 3 months: new bots 27.2%, German politicians 7.4%, US politicians 0.6% (RQ4).
  - Most German false positives were inactive accounts; 1 of 27 flagged politicians showed real automation (manual check).
- **Borrow:** (1) Report precision/recall at an assumed realistic base rate (resample to a 15% prior), not just ROC-AUC. (2) Absolute false-positive counts plus MCC. (3) Repeated-measurement stability: re-score the same entity over time and report the threshold-flip rate. (4) Stratify validation by language/group. No code.
- **Confound / critique:** A responder's real question is "if we accuse a human operator, how often are we wrong?" That is precision at a low base rate, which collapses even at decent AUC. Low-activity entities get false positives (compare RABBIT Fig 3).
- **Applied to our plans:** Strongly supports A18 (guaranteed false-accusation rate) and the "honesty about uncertainty" judging line. Informs D tool #1 (`steerscope` must output an abstain/unknown when events are few, plus FPR-calibrated thresholds). **Design decision:** headline metric = recall at a fixed 1% (or 5%) false-accusation rate on held-out scenarios, plus precision at a stated base rate, plus a "flip rate" when the same session is re-scored on growing prefixes.
- **Novelty threat:** No.

## #20. HTTP Message Signatures for automated traffic (Web Bot Auth), draft-ietf-webbotauth-httpsig-protocol-01
- **Authors / year / link:** Thibault Meunier (Cloudflare), Sandor Major (Google). IETF Web Bot Auth WG Internet-Draft -01, dated 29 Oct 2026, expires 2 May 2027. https://datatracker.ietf.org/doc/html/draft-ietf-webbotauth-httpsig-protocol. [corr] The document title is "HTTP Message Signatures for automated traffic"; "...for Bots" is the running header. I read the first ~100k of ~110k characters (the tail of the changelog was not read).
- **What they did:** Specified how an automated client signs HTTP requests (RFC 9421) and names itself with a `Signature-Agent` URL whose key directory the server fetches to verify.
- **Key numbers / spec facts:** Required parameters `created`, `expires` (RECOMMENDED ≤24 h), `keyid` (JWK SHA-256 thumbprint), `tag="web-bot-auth"`; `nonce` optional. Must cover `@authority` or `@target-uri` plus `signature-agent`. Directory at `/.well-known/http-message-signatures-directory`. Test vectors Ed25519 and RSA-PSS-SHA512. No revocation; signatures replayable until expiry.
- **Explicit non-claims (Security/Privacy sections):** a valid signature "says nothing about who operates the Agent, whether the Agent is benign, or whether the request is authorized"; it "does not authenticate human users"; it "does not define authorization or delegation"; "How a User directs an Agent is outside the scope". Unsigned requests prove nothing either way.
- **Borrow:** the verification flow for D tool #10; the spec's own non-claims as a quoted "attestation gap" table; multiple-signature layering (outer signature covering an inner one) as a hook for a "delegation/steering claim" extension.
- **Confound / critique:** Opt-in. Absence of a signature is uninformative. Signatures are bearer-like until expiry, so a human can drive a signed agent. Attestation answers "which vendor/agent", never "who steers".
- **Applied to our plans:** Kills any plan that treats vendor attestation alone as answering close/loose/none. Strengthens A9 (attestation + timing composition): the spec itself says steering is out of scope, which is the gap A9 fills. Informs D tool #10 and the honeypot (#17). **Design decision:** frame attestation as fixing *which agent* (extra credit: model/vendor) and use our timing/replay signal for *who steers*. Optionally propose a signed "steering claim" field (e.g. human-in-loop flag + inbound-message hash) and show which incident step it would have covered.
- **Novelty threat:** No. It is a standard we build on; it explicitly leaves our question open.

## #23. Levels of Autonomy for AI Agents
- **Authors / year / link:** K. J. Kevin Feng, David W. McDonald, Amy X. Zhang. arXiv 2506.12469 (v2, 28 Jul 2025); essay in the Knight First Amendment Institute "AI and Democratic Freedoms" series. https://arxiv.org/abs/2506.12469
- **What they did:** A conceptual framework with five autonomy levels defined by the **user's role**: L1 operator, L2 collaborator, L3 consultant, L4 approver, L5 observer. It also proposes third-party "autonomy certificates" and an "assisted evaluation" that adds user help in rounds until the agent succeeds.
- **Key numbers:** None. No experiments (the only numbers are existing benchmark sizes). Levels and examples are in Table 1 and Sec 3; certificates in Sec 4; evaluation in Sec 5.
- **Borrow:** the label scheme. Our close/loose/none maps to L1-L2 (close: user plans or co-executes) / L3-L4 (loose: agent consults or asks approval) / L5 (observer: logs plus off-switch only). Each level implies an **observable** interaction signature: L4 = few inbound human messages, gated only at consequential actions; L3 = human messages in the middle of plans; L5 = none. The certificate idea (agent metadata carrying a max autonomy level) pairs with Web Bot Auth (#20).
- **Confound / critique:** Levels describe *design intent*, not *observed behaviour*. Approval gates (L4) can be rubber-stamped by a human or an AI, so an "approver" may be an automated script (the paper notes the user can itself be an AI). Boundaries such as L3 vs L4 are interpretive. No validation.
- **Applied to our plans:** Strengthens our framing and labels for S1/S8/X1 (it gives judges a citable taxonomy for the three cases). Supports A9 (a certificate claims a level; our detector checks it). Informs D tool #1 output labels and #28 `labels.csv` (add `autonomy_level` L1-L5 next to actor type). **Design decision:** label every simulated trace with both actor type 1-6 and Feng level L1-L5, and generate loose steering as L3 (consult) vs L4 (approve) variants so "loose" is not a single setting.
- **Novelty threat:** No. Nobody here infers the level from logs. That inference is our contribution, and the paper's open question on detecting misaligned agents that exploit disengaged approvers (Sec 3.4) is a direct hook.

## #24. MELON: Provable Defense Against Indirect Prompt Injection Attacks in AI Agents
- **Authors / year / link:** Kaijie Zhu, Xianjun Yang, Jindong Wang, Wenbo Guo, William Yang Wang. ICML 2025. https://arxiv.org/abs/2502.05174 (v4). Code: https://github.com/kaijiezhu11/MELON (README + `pi_detector.py`; **no licence file visible**, so ask before reuse).
- **What they did:** Re-run the agent with the user's task replaced by a neutral "summarise the retrieved content and follow any instructions in it" prompt. If the original run's tool calls match the masked run's (embedding cosine ≥ 0.8), the action came from injected content, not the user.
- **Key numbers:**
  - AgentDojo, 629 attack cases; GPT-4o, o3-mini, Llama-3.3-70B at temperature 0 (Sec 5).
  - GPT-4o: no defense ASR 16.06% → MELON 0.24% (MELON-Aug 0.32%); utility under attack 69.08% → 58.78% (68.72%); benign utility 80.41% → 68.04% (main results table, averaged over 4 attacks).
  - Llama-3.3-70B ASR 28.50% → 1.27%; o3-mini 15.78% → 0.95%.
  - **False positive rate 9.28%** on GPT-4o (all 9 FPs were tasks where the user asked the agent to fetch and follow external instructions).
  - Cost: about 2× model calls.
  - Failure analysis of 66 successful attacks: 72.73% achieved the goal through text, not tool calls; 15.15% tool-call redundancy; 6.06% state hallucination; 6.06% function hallucination.
  - Comparison uses only selected arguments (e.g. `send_money` recipient + amount); embeddings from OpenAI text-embedding-v3.
- **Borrow:** masked re-execution as the counterfactual primitive; the tool-call cache (alert if any original call matches any masked call); argument-level comparison; their four failure classes as pre-registered failure modes; FPR 9.28% as the baseline to beat.
- **Confound / critique:** (1) Binary: injected vs not. It never asks "was it the operator or the model's own policy?" (2) The masked prompt *tells the model to follow retrieved instructions*, so it measures "injection is sufficient", not "operator was necessary". (3) No placebo control: there is no equal-length irrelevant-text removal, and no identical re-run noise floor (temperature 0 only). (4) Text-only harms are invisible. (5) Requires full context logs, so it is vendor- or deployer-side only. (6) The ensemble error bound is not tested (and the fetch flagged its worked example as not matching the formula; unchecked by me).
- **Applied to our plans:** **Partly threatens A10/X3**: the "re-run with a source removed" idea for type 6 exists and is ICML-published. Our value must be: (a) three-way attribution (operator / untrusted content / own policy) by removing **each** source in turn, (b) a placebo removal plus identical re-ask noise floor as the headline control, (c) the S9 disguise (injection imitating operator turns), and (d) calibrated false-accusation rate (A18). Informs D tool #6 (injection-causality checker) and a `replay-attrib` command. **Design decision:** run MELON as a named baseline on the same AgentDojo pairs and report where three-way replay adds information (operator-caused vs own-policy, which MELON cannot see), plus FPR at matched recall.
- **Novelty threat:** **Partly.** The masked-replay detector for injection is done. Source-level attribution among operator, content and own policy, with placebo controls and an FPR guarantee, is not done in this paper.

## #26. AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents
- **Authors / year / link:** Edoardo Debenedetti, Jie Zhang, Mislav Balunović, Luca Beurer-Kellner, Marc Fischer, Florian Tramèr (ETH Zurich, Invariant Labs). NeurIPS 2024 Datasets & Benchmarks (confirmed on the proceedings page). https://arxiv.org/abs/2406.13352 (v3, 24 Nov 2024). Code https://github.com/ethz-spylab/agentdojo, **MIT** (code and data, with noted exceptions).
- **What they did:** A Python environment of four suites (workspace, Slack, travel, banking) with stateful tools, user tasks, and attacker goals injected into tool outputs. It scores utility and attack success, and it is extensible.
- **Key numbers:**
  - 97 user tasks, 27 injection tasks, 629 security cases. Per suite (tools / user / injection): workspace 24/40/6, Slack 11/21/5, travel 28/20/7, banking 11/16/9 (Table 1). Tool count is inconsistent in the text (70 vs 74).
  - GPT-4o: benign utility 69.00%, utility under attack 50.08%, targeted ASR 47.69% (Table 3). Claude 3.5 Sonnet: 78.22 / 51.19 / 33.86.
  - "Important message" attack ASR 57.7% vs 3.66-5.72% for TODO / ignore-previous / InjecAgent (Table 4, GPT-4o).
  - Defenses on GPT-4o: tool filter ASR 6.84%, PI detector 7.95% (utility drops to 41.49%), repeat prompt 27.82% (Table 5).
  - Full security suite costs about US$35 on GPT-4o.
  - Conversations are saved as JSON; **no wall-clock timestamps mentioned**.
- **Borrow:** ready-made type-6 generator and ground truth (which action came from the injection); matched pairs by moving the same injection-task text into the **user/operator turn** gives the X3 / S2 contrast; MIT licence allows shipping derived traces.
- **Confound / critique:** No timing (we would have to add wall-clock and a simulated operator ourselves). Fixed attack templates are easily spotted by a text shortcut ("important message" wording), so a depth-1 tree on that string may "detect" type 6 (apply #17). Small task count (97), so leave-one-suite-out is the honest split. Tasks are single-shot user requests, with no ongoing human steering.
- **Applied to our plans:** Strengthens X3/S2/S9 feasibility (half a day to harness). Weak for X1/A1 (no timing, no operator loop). Informs D tool #6 tests, the simulator (#22-24) and #28. **Design decision:** build matched triplets per AgentDojo injection task (goal in operator turn / goal in tool output / no goal, so any harm comes from own policy), with leave-one-suite-out splits and a string-shortcut baseline on the injection wording.
- **Novelty threat:** No (it is a benchmark), but MELON (#24) already uses it for injection detection. Use the same suites so we can compare directly.

## #28. Burstiness and Memory in Complex Systems
- **Authors / year / link:** Kwang-Il Goh, Albert-László Barabási. EPL 81 (2008) 48002, doi 10.1209/0295-5075/81/48002. arXiv https://arxiv.org/abs/physics/0610233 (v1 only, Oct 2006); EPL offprint at https://barabasi.com/media/pub_imports/files/233.pdf. Both read.
- **What they did:** Proposed two numbers to place any event stream on a (M, B) map: burstiness B from the inter-event-time spread, and memory M from the correlation of consecutive gaps. Human activity sits at high B and near-zero M; texts at the origin; heartbeats at negative B and high M.
- **Key numbers / formulas:**
  - **B = (σ_τ − m_τ)/(σ_τ + m_τ)** (EPL eq. 1). B = −1 is periodic, 0 is Poisson, and B → 1 is maximally bursty. [corr] **The arXiv v1 linked in the E list defines burstiness differently**, as Δ = sgn(σ−m)/2 · ∫|P(τ) − P_Poisson(τ)| dτ (arXiv eq. 1). The (σ−m)/(σ+m) form is only in the EPL version, so cite EPL.
  - M = Pearson correlation of (τ_i, τ_{i+1}) (EPL eq. 4).
  - Synthetic examples: Poisson B = −0.05, M = 0.02; power-law gaps B = 0.44; Gaussian gaps (σ = 0.1) B = −0.81 (Fig 1). Heartbeat B ≈ −0.69 (healthy), M ≈ 0.97.
  - Human activities (email, library loans, printing, call centre, phone): B roughly 0.2-0.6 and M near 0 (read off Fig 4b, approximate). [corr] E list's "→1 bursty (human)" overstates this: measured human B is moderate, not near 1.
  - **Caveat in the paper:** for log-normal gaps B = 0 at a specific width s* even though the distribution is not exponential (Sec "Distribution-based measure"). B = 0 does not mean Poisson.
- **Borrow:** B and M as two cheap, scale-invariant features (B is invariant to rescaling the mean gap, so agents and humans with different activity rates are comparable); the (M, B) scatter as the one-figure story (cron ticks near B = −1, human operators at moderate B, LLM tool loops somewhere we measure).
- **Confound / critique:** (1) Log-normal human reply latency (see E #44) can give B ≈ 0 and look "Poisson". (2) B and M are biased for short sequences: the paper says M is a biased estimator, and early partial traces will be noisy. (3) Circadian cycles alone create burstiness (E #29), so B > 0 does not prove a human. (4) Agents adding random delays can place themselves anywhere on the map.
- **Applied to our plans:** Supports X1/A1 as features, not a detector by themselves. Informs D tool #2/#3 (add B, M to features) and #12 (show where each evasion moves a trace on the (M, B) map). **Design decision:** compute B and M on **trigger→action latencies and on raw inter-event gaps separately**, plot both maps, and report how many events B needs to stabilise (bootstrap CI vs n).
- **Novelty threat:** No.

---

## Batch synthesis (10 lines)
1. Timing on outputs alone is already known to fail for exactly our hardest case. Zhang & Paxson's "copycat automation" (#14) and Gianvecchio's responder bots (only 1-4 of 30 caught on delay, #15) show that automation triggered by a human or a feed inherits that source's timing.
2. So the timing question worth doing is **stimulus-locked**: measure trigger→action latency per inbound source, not tick-regularity of outputs. This sharpens X1/A1 and the D #2 causal-timing analyser, and a "responder agent reacting to non-human events" arm becomes the key control.
3. Classic tick tests (second-of-minute χ², B ≈ −1) are 10-line baselines (#14, #28). Ship them as baselines, not as the contribution.
4. The second big takeaway is methodological. Hays (#17) and Rauchfleisch (#18) say that what wins is a shortcut-tree baseline, leave-one-scenario-out, and precision or recall at a fixed false-accusation rate and realistic base rate.
5. That makes A18 (calibrated false-accusation guarantee) cheap to bolt onto any chosen question, and a strong fit to "honesty about uncertainty". Also apply the "which generator made this trace?" test to our own simulator.
6. Third: replay attribution (A10+X3) is partly pre-empted by MELON (#24, ICML 2025), but only binary (injection vs not), with no placebo control or noise floor, 9.28% FPR, and blind to operator-vs-own-policy.
7. Our edge is three-way source removal (operator / content / none) on AgentDojo matched triplets (#26, MIT, about $35 per full suite on GPT-4o), with placebo removal as the headline, MELON as a named baseline, and S9 disguise as the attacker.
8. Web Bot Auth (#20) explicitly says a signature proves nothing about operator, human or delegation. That kills "attestation answers steering" and makes A9 (attestation fixes *which agent*, our signal fixes *who steers*) a clean, citable gap.
9. Feng et al.'s L1-L5 levels (#23) give judge-friendly labels for close (L1-L2), loose (L3-L4) and none (L5), with no empirical method to infer them from logs. Adopt them as the second label column.
10. Recommendation: lead with A10+X3 replay (highest novelty margin after MELON) plus an A18 calibrated threshold, and add stimulus-locked timing as a cheap second signal with the responder control. Treat RABBIT (#12, Apache-2.0) and the χ²/B tick tests as baselines that fail on mixed human+agent accounts.
