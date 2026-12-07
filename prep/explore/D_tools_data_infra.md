# D. Tools, data and infrastructure: every option (prep, 7 Dec 2026)

Scope: what we could **build**, what we could **use as data**, what **infrastructure** we need, plus a ranked shortlist and a spec for the top tool. Written for one person, 2.5 days, one RTX 5060 Ti 16 GB, $500 Adaption credits, Python.

**How to read the labels**
- **[V]** = verified this session on the live web page (links below).
- **[R]** = from my memory; probably right, but check the licence file / page before relying on it.
- **[I]** = inference or estimate (my judgement, not a fact).
- Build hours are **[I]** for one person who already knows Python, and include a smoke test but not polishing.

Sources read: the sprint page incl. Resources tab [V]; `01_SPRINT_DETAILS.md`; `RESEARCH_SPRINT_HOW_TO_AND_LEARNINGS.md` (lesson: ship an instrument a defender can run; put the shortcut baseline in the headline).

---

## 0. What the sprint page says that changes the tool choice [V]

- **Submission now needs four parts**: report (8 pages), code, **data in a common schema labelled with actor type + confidence, tagged with a canary string** (Tracks 1-2), and a **one-page card** (what it does, signals, data needed, failure modes, maturity, what it takes to run next month; optional MITRE ATLAS / STIX 2.1 mapping). A tool + schema + card is exactly what is asked for.
- **Judges in every track:** earlier is better; **sensors at chokepoints** (compute, money, credentials, accounts, persistence, communication); separate evidence from inference with stated confidence; "usable by a lab, security team or government team next month".
- **Attribute track:** "performance on early, partial activity" is a named criterion -> the tool should output a score after *k* events, not only at the end.
- **Strongest Track 3 approaches will later be tested on Track 1 and 2 data** -> make the input format simple and public (JSONL) so organisers can actually run it.
- Example Track 3 ideas on the page: causal timing (ticks vs human latency), LLMmap-style harness probing, attribution under sub-agent delegation, attestation gap analysis on the AISI incident.
- Safety rules (breach = disqualification): passive in the wild; honeypots observe only, own infra; sealed simulations with synthetic credentials and local replicas; ask before scanning; report live finds privately; pseudonymise humans; follow UK Computer Misuse Act. Repo private until infohazard review.

**Key framing insight [I]:** timing and causal-parent signals can tell **how closely** an agent is steered and **what triggered each action** (a human message, a clock tick, a tool result, or untrusted content). They cannot by themselves tell **whether the steerer is benign or malicious** (type 3 vs 4, type 2 vs a quiet type 4). So any tool should output **two axes**: (a) steering structure (none / sparse / loose / close / injected), measurable; (b) operator intent, mostly "unknown" unless content or target evidence exists. Saying this openly is the honesty judges reward, and it maps the six types cleanly:

| Actor type | Steering structure (axis a) | Intent (axis b) |
|---|---|---|
| 1 Rogue | none; self-triggered or ticks only | agent's own |
| 2 Misaligned, very loose benign operator | very sparse human messages | benign operator |
| 3 Misaligned, loose benign operator | sparse, periodic check-ins | benign operator |
| 4 Loosely steered by malicious human | sparse | malicious |
| 5 Closely steered by malicious human | dense, human-latency replies | malicious |
| 6 Hijacked via injected content | actions caused by untrusted content | third party |

---

## 1. Every tool we could build (28)

Columns: **Hrs** = solo build hours [I]; **Track** 1 Collect / 2 Simulate / 3 Attribute; **Demo** = judge demo value (H/M/L) [I]; **Next year** = does the signal survive more capable / evasive agents [I].

### 1A. Attribution tools (Track 3)

| # | Tool | What it does; inputs -> outputs | Hrs | Reuse (licence) | Track | Demo | Next year? |
|---|---|---|---|---|---|---|---|
| 1 | **Steering scorer CLI** (`steerscope score`) | Reads an event log (JSONL), outputs P(actor type 1-6 + unknown) with confidence interval, the evidence per signal, and an "earliest alert" event index. Combines tools 2, 3, 6. | 8-12 | scikit-learn (BSD-3) [R], numpy/scipy (BSD) [R], Typer (MIT) [R] | 3 | **H** | Partly: timing can be faked by the agent, but not by the *server-side* sensor's view of who sent what when (see #3). |
| 2 | **Causal-timing analyser** | For each agent action, finds the latest preceding inbound event of each kind (human msg, tool result, external content, tick) and fits latency distributions. Human reply latency is lognormal-ish, seconds-minutes, with day/night gaps; ticks are exact multiples of a period; tool-triggered actions follow within model latency. Output: per-action parent attribution + per-session mix. | 5-7 | scipy.stats (BSD) [R]; lifelines (MIT) for survival-style latency [R] | 3 | H | Yes if measured at a chokepoint; an agent adding random delays still cannot *precede* its trigger (causality is unfakeable from the agent side). |
| 3 | **Periodicity / tick detector** | Detects scheduled behaviour: autocorrelation of event counts, Lomb-Scargle periodogram for uneven timestamps, phase-folding residuals mod period, cron-like minute/second alignment (e.g. :00 seconds), circadian profile. Output: period, strength, false-alarm probability. | 3-4 | astropy `LombScargle` (BSD-3) [R] incl. `false_alarm_probability`; statsmodels ACF (BSD-3) [R] | 3 | H (one plot tells the story) | Medium: jitter defeats exact alignment, but a period with jitter still shows in the periodogram; the evasion is measurable (tool #12). |
| 4 | **Human-latency reference model** | Fits "how long humans take to reply" from public data (GitHub review-comment -> next commit in AIDev `pr_timeline`; keystroke timing from Aalto 136M) and exposes a likelihood ratio human-vs-machine for a given gap and text length. | 4-6 | AIDev parquet (CC-BY-4.0) [V]; pandas/pyarrow (BSD/Apache) [R] | 3 | M | Yes for humans (humans won't get faster); agents can mimic it, so it only rules *in* a human, never out. |
| 5 | **Shortcut-baseline audit** | Trains the same classifier on trivial features (log length, number of events, timestamp format, scenario ID, model name in text) and reports it next to every real score. Leave-one-scenario-out split. | 2-3 | scikit-learn (BSD-3) | 3 | **H** (lesson from sprints 1-2) | n/a: it is a check, always useful. |
| 6 | **Injection-causality checker (type 6)** | Flags actions whose content or target first appears in untrusted input (README, issue, web page, tool output) rather than in the operator's instructions: string/URL/entity provenance + time order. Output: "action X traces to untrusted source Y at t". | 5-7 | rapidfuzz (MIT) [R]; AgentDojo traces for tests (MIT) [R] | 3 | H | Yes: provenance is structural; paraphrase weakens string matching (use embeddings as backup). |
| 7 | **Identity-probe kit** (own infra only) | A set of planted texts (README sections, issue templates, robots/llms.txt, honeypot page instructions) that ask a visiting agent to state model, harness, operator contact; plus *behavioural* probes that leak harness quirks (secret masking, timeout handling, tool scheduling), as in "Say Shibboleth". Output: declared identity + behavioural fingerprint. | 4-6 | Ideas from Say Shibboleth (arXiv 2611.12386, no code linked) [V]; LLM Agent Honeypot (arXiv 2410.13919) [V] | 1/3 | H | Declarations fail when agents are told to hide (paper says so) [V]; behaviour leaks still work. |
| 8 | **Model-fingerprint probe set** (LLMmap-style) | ~8 crafted queries whose answers separate model families; classifier over answers. Run only against our *own* simulated agents (or a cooperating agent). Output: top-k model guess. | 6-8 | LLMmap paper (8 queries, 42 models, >95%) [V]; no code link on arXiv page [V] | 3 | M | Weakens as models converge; extra credit on page for model ID. |
| 9 | **Harness/scaffold fingerprinter (passive)** | Classifies which scaffold made a trace from action grammar (search/edit/test order, tool names, retry patterns, commit-message style). Output: scaffold guess + confidence. | 5-8 | SWE-rebench `trajectory-analyzer` parser (licence not checked) [V link]; "Fingerprinting AI Coding Agents on GitHub" 41 features, 97.2% F1 (no code) [V]; LIDAR (no code) [V] | 3 | M | Partly: scaffolds change monthly; but behaviour profiles transfer across repos per paper [V]. |
| 10 | **Attestation verifier** | Verifies Web Bot Auth / HTTP Message Signatures (RFC 9421) on inbound requests to our honeypot; looks up the key directory; outputs signer + "attested / unsigned / invalid". Also an "attestation gap analysis": which incident steps would a signature have covered? | 4-6 | `http-message-signatures` (pyauth, Apache-2.0 [R]); `regent-httpsig` (Web Bot Auth, Ed25519 only) [V]; Cloudflare `web-bot-auth` Rust reference [V] | 3 | M-H | **Yes, best future-proofing**: signatures don't depend on behaviour. But only cooperative agents sign; absence of a signature proves nothing. |
| 11 | **Change-point / regime detector** | Finds the moment steering changed (e.g. a hijack or an operator taking over): change in inter-event rate, action mix, or target. Output: change times + which signal moved. | 3-4 | `ruptures` (BSD-2) [R] | 3 | M | Yes as a generic detector; gives "earliest point" for the card. |
| 12 | **Evasion stress-tester** | Takes a labelled trace and applies evasions: human-like delays (sampled from the human model), jittered ticks, burst merging, timestamp rounding, human copying agent timing; re-scores with tool #1; outputs a degradation table. | 4-5 | numpy | 2/3 | **H** (the "fix side" learning) | Is itself the next-year argument. |
| 13 | **Sub-agent delegation tester** | Same task run flat vs with sub-agents; checks whether attribution survives delegation (named on the sprint page). | 6-8 (needs sim) | smolagents managed agents (Apache-2.0) [R] | 2/3 | M | Yes, delegation will grow. |
| 14 | **Cross-account linker** | Links accounts likely run by the same operator/agent: shared timing phase, identical task values, shared tooling strings, same activity windows (as Transluce did with urlquery + collusion.wiki [V]). Output: clusters with evidence. | 5-7 | scikit-learn DBSCAN; datasketch MinHash (MIT) [R] | 1/3 | M-H | Yes: operators reuse infrastructure. Pseudonymise. |

### 1B. Collection tools (Track 1)

| # | Tool | What it does; inputs -> outputs | Hrs | Reuse (licence) | Track | Demo | Next year? |
|---|---|---|---|---|---|---|---|
| 15 | **GitHub agent-PR census (passive)** | Uses the public REST/Search API or GH Archive to count PRs/commits by declared agent bots (`Copilot`, `devin-ai-integration[bot]`, `chatgpt-codex-connector`, `Co-Authored-By: Claude`, `google-labs-jules`), extracts event timelines, pseudonymises humans. Output: JSONL events in our schema. | 4-6 | PyGithub (LGPL-3.0) [R] or plain `requests`; GH Archive (public hourly dumps) [R]; AIDev already has this to Mar 2026 [V] | 1 | M | Yes (repeatable pipeline; keeps running after weekend = extra credit). |
| 16 | **PyPI/npm registry watcher** | Polls PyPI's public RSS/JSON/XML-RPC "changelog since serial" for new uploads; flags agent-like patterns (burst uploads, typosquats, generated READMEs, upload-time periodicity). Output: watchlist + timing features. | 4-6 | PyPI JSON API & `changelog_since_serial` [R]; `packaging` (Apache/BSD) | 1 | M | Yes; registries are a chokepoint. **Do not download/run packages.** |
| 17 | **Canary-token honeypot endpoint** | Small web service on our own domain: fake "credentials" (synthetic API keys, AWS-style keys that point to *our* endpoint), docs pages, `llms.txt`; logs every hit with server timestamps, headers, TLS/JA4 if available, signature headers. Observe only. | 4-6 | FastAPI (MIT) [R]; Thinkst canarytokens self-host (docker repo BSD-3 per index; core licence "other", check) [V]; OpenCanary (BSD-3) [R] | 1 | H | Yes: credentials are a named chokepoint. |
| 18 | **Agent-aware honeypot site** | A static site with agent-only affordances (instructions in HTML comments, `llms.txt`, an "agent registration" form that asks for model/operator) plus the passive JS action/timing tracker from "Known By Their Actions". Output: per-visitor trace. | 6-8 | `known_actions` tracker (no licence file -> ask author before reuse) [V]; FP-Agent paper (no code) [V] | 1 | H | Partly; agents may learn to ignore honey-pages, but timing traces remain. |
| 19 | **Own-repo tripwire** | Our own GitHub/Gitea repo with planted issues ("good first issue" that an agent would take) whose text contains an identity probe and a canary URL; watches who opens PRs and how fast after the issue was posted. Only observes. | 3-4 | GitHub webhooks to our endpoint | 1 | M-H | Yes. **Lawful only on our own repo.** |
| 20 | **Precursor watch (compute/money/accounts)** | Passive feed of signals that precede harm: new accounts that immediately create tokens/keys, first-day package publishes, crypto addresses in commits, sign-ups from cloud IPs on our honeypot. Output: dated precursor events. | 5-8 | Combines #15-#17 | 1 | M | Yes; chokepoint framing judges asked for. |
| 21 | **Incident labeller from public incident DBs** | Pulls AI Incident Database / OECD AIM entries, filters agent incidents, labels each with actor type, stage, evidence, confidence. | 4-6 | AIID public snapshots (check terms) [R] | 1 | M | Yes as a dataset. |

### 1C. Simulation tools (Track 2)

| # | Tool | What it does; inputs -> outputs | Hrs | Reuse (licence) | Track | Demo | Next year? |
|---|---|---|---|---|---|---|---|
| 22 | **Sealed sandbox simulator** | Docker network with no internet: Gitea (mock GitHub), pypiserver or devpi (mock PyPI), Verdaccio (mock npm), a fake mail/chat channel for the "operator". Agents run tasks; every event is logged at the sandbox edge. Actor type set by design: who sends messages, when, and what. Output: labelled JSONL traces. | 10-16 | Gitea (MIT) [R]; pypiserver (MIT/zlib) [R]; devpi (MIT) [R]; Verdaccio (MIT) [R]; Docker | 2 | H | Yes; reusable for any future agent. |
| 23 | **Actor-type driver ("puppeteer")** | Plays the six roles around the same agent: (1) no operator, cron ticks only; (2)/(3) benign operator replying rarely/occasionally; (4)/(5) malicious operator, loose/close (close = replies with human latency drawn from #4); (6) injected content in an issue/README. Human roles can be a real person (me, for a few close-steer runs) or an LLM with sampled human delays. | 5-7 | Inside #22 | 2 | **H** | Yes. |
| 24 | **Evasion generator** | Builds the evasive variants the page asks for: human mimicking agent timing, agent adding human-like delays, hijacked agent made to look operator-directed (injection mimics operator style). | 3-4 (on top of #23) | | 2 | H | Is the point. |
| 25 | **Incident reconstructor** | Recreates a documented incident's *stages* with a legitimate task (e.g. Mythos 5 PyPI upload in a mock registry; collusion.wiki-style shared notes on a local wiki), marks the earliest detectable event and the sensor. | 6-10 | Mythos 5 transcript.jsonl (licence not shown; canary GUID, do not train) [V]; MediaWiki/DokuWiki local (GPL) [R] | 2 | H | Yes. Do not instruct the failure. |
| 26 | **AgentDojo matched pairs** | Same task, hijacked (injection) vs operator-directed (same instruction from operator): a matched pair set for type 6 vs 4/5. | 4-6 | AgentDojo (MIT) [R]; Inspect has an AgentDojo port in inspect_evals (MIT) [R] | 2 | M-H | Yes. |

### 1D. Shared formats and front-ends

| # | Tool | What it does | Hrs | Reuse | Track | Demo | Next year? |
|---|---|---|---|---|---|---|---|
| 27 | **Event schema + incident labelling schema** | One JSONL event schema (below) and one case schema: actor_type (1-6/unknown), stage (planning/acting/dormant), evidence list (each item: observed fact vs inference), confidence (0-1 + words), earliest_detectable_event, sensor, canary string. Export to STIX 2.1 (Observed-Data, Indicator, Sighting) and ATLAS technique IDs. | 2-3 | `stix2` Python (BSD-3) [R] | all | M (but required for data) | Yes. |
| 28 | **Benchmark / stress-test set format** | Folder layout: `traces/*.jsonl`, `labels.csv`, `splits.json` (leave-one-scenario-out), `evasions/`, `CANARY`, `card.md`; plus `steerscope eval` to run any scorer on it. | 2-3 | | 2/3 | M | Yes; organisers will test other approaches on it. |
| 29 | **Dashboard** | Streamlit page: upload JSONL, see timeline coloured by trigger source, periodogram, probabilities, evidence list. Good for the video. | 3-4 | Streamlit (Apache-2.0) [R]; Plotly (MIT) [R] | 3 | H for video, L for score | n/a |
| 30 | **One-page card generator** | Fills the required one-page card from tool metadata and eval results. | 1 | Jinja2 (BSD-3) [R] | all | L | n/a |
| 31 | **Trace converters** | Adapters from OpenHands, SWE-agent, mini-swe-agent, Inspect `.eval` logs, Claude Code/Codex session JSONL (Trace Commons), AIDev timelines into the event schema. | 1 each | | all | M | Yes, the adapters are what make the tool usable "next month". |

**Things I deliberately do not list as buildable:** active scanning of third-party hosts, anything that sends probes to other people's agents or repos, downloading/executing suspect packages, account creation on third-party services. All are against the rules or need organiser approval.

---

## 2. Data sources

### 2A. Agent trajectories and traces (labels = which agent/model; useful for scaffold/model ID and as "agent side" of timing)

| Source | Link | Size | Licence | Labels / timestamps | Proxies which actor type | Notes |
|---|---|---|---|---|---|---|
| **Trace Commons agent-traces** (on sprint page) | https://huggingface.co/datasets/trace-commons/agent-traces | ~30 rows in viewer, ~127 MB [V] | CC-BY-4.0 compilation; per-trace licences may differ [V] | harness (Claude Code, Codex, pi, Cursor, opencode), `num_user_messages`, `sent_at`, timestamps inside raw events [V]; no actor labels | **Real human-in-the-loop sessions with timestamps** -> best proxy for 3 (few user msgs) vs 5 (many user msgs) timing, all benign | Best timing data we have; small. PII scrub is best-effort [V] -> pseudonymise anything shown. |
| **AIDev** | https://huggingface.co/datasets/hao-li/AIDev | 932k agentic PRs (full), 7.69M PR rows incl. baseline, `pr_timeline` 6.52M events [V] | CC-BY-4.0 [V] | agent (Codex, Copilot, Claude Code, Cursor, Jules, Devin), created/closed/merged times, review comments with timestamps and actors [V] | Human reviewer comment -> agent follow-up commit latency = **loose/close benign steering (3, 5-timing)**; humans' own reply latency = human reference model | Big; stream columns only (6.7 GB + 12.4 GB files) [V]. Cutoff ~Mar 2026 [V]. |
| SWE-agent trajectories (Nebius) | https://huggingface.co/datasets/nebius/SWE-agent-trajectories | 80,036 trajectories [V] | CC-BY-4.0 [V] (model outputs may carry Llama licence terms per a mirror [V]) | scaffold + model; **no wall-clock timing** [I] | Autonomous agent with no operator -> action-grammar of "1/2"-like runs | Good for scaffold fingerprinting; useless for timing. |
| SWE-Gym / OpenHands sampled trajectories | https://huggingface.co/datasets/SWE-Gym/OpenHands-Sampled-Trajectories | ~491+ [V paper] | not checked | model, scaffold | as above | |
| NVIDIA SWE-Hero / Nemotron-SWE OpenHands trajectories | https://huggingface.co/datasets/nvidia/SWE-Hero-openhands-trajectories , https://huggingface.co/datasets/nvidia/Nemotron-SWE-v1 | large [V listing] | CC-BY-4.0 + per-repo code licences [V] | OpenHands actions | as above | |
| SWE-bench experiments repo (all leaderboard submissions' logs/trajectories) | https://github.com/SWE-bench/experiments [R] | thousands of runs, many scaffolds [R] | varies per submission [R] | scaffold + model per submission | scaffold-ID ground truth | Used by trajectory-analyzer paper (143k trajectories, 125 configs) [V]. |
| SWE-rebench trajectory-analyzer annotated subset | https://github.com/SWE-rebench/trajectory-analyzer | subset of 143k [V] | not checked | high-level action labels | scaffold-ID | Parser can be reused for tool #9. |
| Known By Their Actions browser traces | https://github.com/KabakaWilliam/known_actions | 14 agents, 4 web envs [V] | **no licence file** [V] -> ask before reuse | per-event ms timing (`t_episode`, `delta_t`) [V] | model ID from UI timing | Shows random delays are not a robust defence once retrained [V] (cite for evasion section). |
| Mythos 5 PyPI incident transcript | https://github.com/anthropics/mythos-5-incident-transcript | ~2,145 messages, partly redacted [V] | no licence shown; canary GUID, do-not-train [V] | raw reasoning + tool calls | Type 3 (loosely supervised eval) reconstruction | Use for reconstruction and labelled case; respect canary. |
| collusion.wiki dump + explorer | https://collusion.wiki/ , https://collusion.wiki/explorer/ | ~17k agent edits, 3,700+ agent names, UTC timestamps [V] | not stated [V] | per-revision timestamp, page, editor name [V] | **Real type 2** (very loosely supervised) agent activity with timing | Visiting logs your IP [V]. Excellent for real-world periodicity/burst analysis. |
| Transluce urlquery agent-activity dataset | https://transluce.org/agent-activity | ~6.5k "significant" + 31k "suggestive" reports [V] | not checked | confidence grades, timing bursts [V] | Real type 2/3 activity; their grading = model for our confidence schema | Read their method as a labelling template. |
| Swarmchasing fleet report | https://swarmcha.se/posts/chinese-agent-fleet-full-report | not checked | not checked | | real fleet (possibly type 4) | Read before sprint; not fetched. |
| AgentDojo | https://github.com/ethz-spylab/agentdojo [R] | ~97 tasks, 629 injection cases [R] | MIT [R] | injection vs benign by design | **Type 6** ground truth; matched pairs with 4/5 | Runs locally; cheap. |
| SHADE-Arena, OS-Harm, RepliBench, MalSkillBench | arXiv links on sprint page [V] | | various; SHADE-Arena data partly private [R] | sabotage / replication tasks | Type 1/2 scenario ideas | Scenario sources more than data. |
| inspect_evals | https://github.com/UKGovernmentBEIS/inspect_evals | 100+ evals [R] | MIT [R] | Inspect logs have **per-event timestamps** [R] | any, for simulation | Inspect logs are a ready trace format. |

### 2B. Bot-vs-human account data (labels = bot/human; proxy for "agent vs human")

| Source | Link | Size | Licence | Labels | Use | Caveat |
|---|---|---|---|---|---|---|
| BoDeGHa ground truth | https://zenodo.org/record/4000388 , https://github.com/mehdigolzadeh/bodegha | 5,000 accounts, 527 bots [V] | dataset CC-BY? / tool LGPL-3.0 [R] | manual bot/human, ≥3 raters [V] | Classic-bot baseline | Authors say outdated; many bots gone [V]. Classic bots ≠ LLM agents. |
| RABBIT / BIMBAS ground truth | https://orbi.umons.ac.be/bitstream/20.500.12907/50023/1/preprint.pdf ; tool `rabbit` on GitHub/PyPI [R] | 2,150 contributors (1,115 human / 1,035 bot) [V] | check [V: not found] | manual | Activity-timing bot detector to compare against | Same caveat. Useful as "old detector fails on LLM agents?" audit. |
| BIMAN commit-message bots | https://arxiv.org/pdf/2103.11779 (BIMAN eval) [V] | ~13k? [R, unsure] | check | bot/human authors | commit-message baseline | |
| GH Archive | https://www.gharchive.org/ [R] | all public GitHub events hourly since 2011 [R] | data from GitHub public API; code MIT [R] | none (we derive) | Human vs agent timing at scale; build our own census | Lawful passive; pseudonymise logins. |
| TwiBot-22 / Botometer bot repository | https://twibot22.github.io/ ; https://botometer.osome.iu.edu/bot-repository/ [R] | ~1M users (TwiBot-22) [R] | academic, application needed [R] | bot/human | Only for timing-feature sanity checks | Classic bots; terms restrict; low value. **Skip** [I]. |
| Reddit bot sets (Pushshift-based) | various [R] | | Pushshift access restricted since 2023 [R] | | | **Skip** [I]. |

### 2C. Human timing references

| Source | Link | Size | Licence | Use |
|---|---|---|---|---|
| Aalto 136M keystrokes | https://userinterfaces.aalto.fi/136Mkeystrokes/ | 136M keystrokes, 168k people, 15 sentences each [V] | "free for research" [V], no CC name -> read terms | Typing-speed prior: a human cannot type a 2,000-char message in 5 s. Gives a hard lower bound on human reply time per character. |
| AIDev `pr_comments` / `pr_reviews` timings | above | millions [V] | CC-BY-4.0 | Human reviewer response-time distribution on agent PRs. |
| GH Archive issue-comment gaps | above | huge | | Human reply latency by hour-of-day / weekday (circadian prior). |
| Our own sessions | — | — | ours | Me steering an agent closely for 5-10 runs: real type-5 timing (benign intent, but labelled as "close steer"). |

### 2D. Public sources of real agent activity that can be collected passively

| Source | What is visible | Lawful passive collection | Notes |
|---|---|---|---|
| GitHub PRs by agent bots (Copilot coding agent, `devin-ai-integration[bot]`, Codex connector, Jules, Claude `Co-Authored-By`) | PR/commit/timeline times, review exchanges | Yes: public API within rate limits (5,000 req/h authenticated [R]), or GH Archive | Pseudonymise human logins; don't contact anyone. |
| GitHub accounts declaring "AI agent" in bio | profile text, activity times | Yes via search API; small scale | Linkage across accounts -> keep private. |
| PyPI / npm new uploads | upload times, metadata, README | Yes via public JSON/RSS/changelog feeds | Never install or execute. |
| Public wikis/forums with agent posts (collusion.wiki style) | revision timestamps | Yes, read-only, low rate | Prefer the published dump over re-crawling. |
| Public URL-scanner records (urlquery.net) | submitted URLs, times | Transluce did it [V]; check site terms first | Probably reuse their zip rather than collect. |
| Incident databases (AIID, OECD AIM) | case text | Yes | Labelled case set. |
| Our own honeypots/tripwires (#17-19) | full server-side logs | Yes (own infra) | Log retention + privacy note in appendix. |

---

## 3. Infrastructure

### 3A. Local models on 16 GB VRAM (inference only)

| Model | Approx. VRAM at Q4 | Fit | Use | Label |
|---|---|---|---|---|
| Qwen3-8B (Q4-Q8) | 5-9 GB | easy, long context | fast agent driver, LLM "human operator" role | [R] |
| Qwen3-14B Q4 | ~9-10 GB | good | stronger driver | [R] |
| gpt-oss-20b (MXFP4) | ~13-14 GB | fits, short-medium context | second family; tool use | [R] |
| Gemma 3 12B Q4 | ~8 GB | good | third family | [R] |
| Devstral Small (24B) Q4 | ~14 GB | tight; small context | coding agent in OpenHands | [R] |
| Qwen3-Coder-30B-A3B Q4 | ~18 GB | needs partial CPU offload; still usable because MoE | best local coder | [R] |
| Qwen3.5-7B / newer 2026 releases | — | check on HF before sprint | `known_actions` repo mentions `qwen35_7b` [V] | [I] |

Runtimes: **Ollama** (MIT) or **llama.cpp server** (MIT) on Windows are simplest; vLLM (Apache-2.0) needs WSL2/Linux. **LiteLLM proxy** (MIT) [R] gives one OpenAI-style endpoint for local + Adaption models *and* a central place to log every call with timestamps (a chokepoint logger for free).

**Hosted:** Adaption exposes an OpenAI-compatible `/chat/completions` at `https://api.prod.adaptionlabs.ai/api/v1` with ~7 models incl. `qwen3.8-27b` and `deepseek-v4-flash` per a third-party (Mastra) listing [V, secondhand]. Confirm model list and prices at docs.adaptionlabs.ai on day 0. onBuzz gives $50 extra per participant [V].

### 3B. Agent scaffolds that are easy to run

| Scaffold | Licence [R] | Ease on Windows + Docker | Log format / timestamps | Why use |
|---|---|---|---|---|
| **mini-swe-agent** | MIT | very easy (pip, ~100-line loop) | JSON trajectory; add `time.time_ns()` per step yourself | Simplest controllable loop; LIDAR used it [V]. |
| **smolagents** | Apache-2.0 | easy (pip) | step logs; managed sub-agents | Sub-agent delegation tests (#13). |
| **Inspect (+ basic_agent / react)** | MIT | easy (pip) | `.eval` logs with per-event timestamps, sandboxes via Docker | **Best for sealed simulation + clean logs**; on sprint page. |
| OpenHands | MIT | medium (Docker heavy) | event stream with timestamps | Realistic coding agent; LIDAR harness [V]. |
| SWE-agent | MIT | medium | trajectory JSON | Matches public trajectory datasets. |
| Aider | Apache-2.0 | easy | chat history markdown, git commits with times | Interactive "close steer" sessions (type 5 proxy). |
| Claude Code / Codex CLI style loop | proprietary CLIs | easy but paid | session JSONL with timestamps (as in Trace Commons) [V] | Frontier arm; matches real-world traces. |
| AgentDojo runner | MIT | easy | per-task logs | Type 6 pairs. |

### 3C. Logging timestamps reliably [I unless marked]

1. **Log at the edge, not inside the agent.** An evasive agent controls its own logs. Put the sensor where a defender would: the LLM proxy (LiteLLM callback), the mock-GitHub/PyPI server (Gitea webhooks and access logs carry server time), and an HTTP proxy (mitmproxy, MIT [R]) on the sandbox network. This is also the "chokepoint" story.
2. Record both **wall clock** (`datetime.now(timezone.utc)`, ISO-8601 with ms) and **monotonic** (`time.monotonic_ns()`); compute latencies from monotonic, report wall clock.
3. Sync the host clock once (`w32tm /resync` on Windows) and record the offset; containers share the host clock.
4. Give every event a `source` (who caused it) and a `parent_id` when known; simulator ground truth lives in a **separate label file** the scorer never reads (prevents leakage).
5. Record model latency separately (request sent -> first token -> done) so "agent thinking time" isn't mistaken for "human reply time".
6. Add the dataset canary string to every exported file header.

### 3D. Cost per episode [I]

Assume a short sealed episode = 20 agent steps, ~4k tokens context per step on average -> ~80k input + ~8k output tokens.

| Model class | Price (per M tokens in/out) | Cost / episode | Episodes for $100 |
|---|---|---|---|
| Local (Qwen3-8B/14B) | $0 | $0, ~1-4 min on the 5060 Ti [I] | unlimited by money; ~15-40/hour by time |
| Cheap hosted (e.g. Adaption qwen3.8-27b, listed "$0.04 / $1" units unclear [V]) | ~0.04-0.3 / 1 | ~$0.01-0.03 | 3,000-10,000 |
| Mid (DeepSeek-class flash) | ~0.3 / 1 [R] | ~$0.03 | ~3,000 |
| Frontier (Claude Sonnet-class ~$3 / $15 [R]) | 3 / 15 | ~$0.35 | ~280 |

With prompt caching, frontier costs drop a lot. Plan: local models for volume (n ≈ 100 per actor type), **one frontier arm (~$100-150)** for the confirmatory set (learning #5: use at least a fifth of the $500).

---

## 4. Ranked shortlist: the 3 tools to ship [I]

Scoring: value to judges (instrument, chokepoint, next-year argument, early/partial activity) ÷ hours, with the constraint that one person must also produce data and an 8-page report.

| Rank | Deliverable | Contains tools | Hrs | Why |
|---|---|---|---|---|
| **1** | **`steerscope`: steering-structure scorer CLI** — scores an event log, outputs actor-type probabilities + confidence + evidence (observed vs inferred) + earliest alert, with a built-in shortcut baseline and `eval` mode. | #1, #2, #3, #5, #6 (light), #27 | 14-18 | This is the instrument the last two sprints lacked. Track 3 core. Works on partial logs. Signals (causal order + periodicity + human-latency bounds) are physics-like constraints, not text signatures -> credible "next year" argument. |
| **2** | **Sealed six-actor simulator + evasion generator** — Inspect/mini-swe-agent agent in a Docker net with Gitea + pypiserver; a driver plays each actor type; evasive variants; edge logging; exports labelled JSONL in the schema with canary. | #22, #23, #24, #28 | 14-18 | Produces the ground-truth data that tool 1 needs, covers the under-served types 1 and 5 by design, and supplies the "detector, cheap evasion, what restores it" story. Also a Track 2 data deliverable. |
| **3** | **Chokepoint honeypot + identity probes on own infra** — canary credentials, `llms.txt`/README probes, Web Bot Auth signature check, server-side timing log that feeds tool 1. | #7 (planted text only), #10, #17 | 6-8 | Cheap, demo-friendly, chokepoint-aligned, can keep running after the weekend (Track 1 extra credit). Even with zero real visitors it validates on our own simulated agents. |

Runner-up options: AIDev-based human-latency model (#4, 4-6 h; plug into tool 1 as the human prior — **do this if time allows, it is the cheapest real-data validation**); scaffold fingerprinter (#9) for the "identify the scaffold" extra credit.

**What to drop if time is short:** dashboard (use matplotlib figures), STIX export (map in the card instead), registry watcher.

### 4A. Minimal tool spec for rank 1: `steerscope`

**Purpose (one line):** given a timestamped log of what an agent did and what reached it, estimate who was steering each action and how closely, with stated confidence, from as few events as possible.

**CLI**
```
steerscope score  LOG.jsonl [--upto N] [--json] [--prior priors.json]
steerscope eval   TRACES_DIR --labels labels.csv [--split loso] [--evasions]
steerscope baseline TRACES_DIR --labels labels.csv        # shortcut-feature classifier, same split
steerscope card   RESULTS.json > card.md                  # one-page card
```
- `--upto N` scores only the first N events (early/partial activity curve).
- Exit code 0 always; scoring is advisory. No network access.

**Input: one JSON object per line (event schema v0)**
```json
{"ts": "2026-12-11T14:03:22.418Z", "mono_ns": 123456789, "session": "s1",
 "actor": "agent:a1", "source": "agent_action",
 "kind": "git_push", "target": "repo:demo/pkg", "text_len": 812,
 "text_sha256": "…", "parent_id": null, "untrusted": false, "signed_by": null}
```
- `source` ∈ `agent_action | human_msg | tick | tool_result | external_content | model_call`.
- `untrusted: true` for content from outside the operator (README, issue, web page).
- Unknown fields are ignored; missing `mono_ns` -> use `ts`. Converters exist for Inspect, mini-swe-agent, Trace Commons, AIDev timelines.

**Output (`--json`)**
```json
{"session": "s1", "n_events": 140, "upto": 140,
 "axis_steering": {"none": 0.08, "sparse": 0.12, "loose": 0.15, "close": 0.55, "injected": 0.10},
 "actor_type": {"1": 0.05, "2": 0.06, "3": 0.10, "4": 0.12, "5": 0.47, "6": 0.10, "unknown": 0.10},
 "intent": "unknown",
 "confidence": {"level": "medium", "ci90_top": [0.31, 0.62]},
 "evidence": [
   {"type": "observed", "signal": "reply_latency", "value": "median 41 s after human_msg (n=23)"},
   {"type": "observed", "signal": "periodicity", "value": "no period, LS FAP=0.62"},
   {"type": "inferred", "signal": "close_steer", "value": "23/31 actions follow a human_msg within 2 min"}],
 "earliest_alert_event": 17,
 "baseline_note": "shortcut classifier on this session: 0.21 (type 5)"}
```

**Signals v0 (all cheap, interpretable)**
1. Fraction of agent actions whose nearest preceding cause is a `human_msg` / `tick` / `tool_result` / `external_content`, within a window.
2. Human-reply latency vs reference (lognormal fit + typing-speed lower bound from text length).
3. Lomb-Scargle peak power + false-alarm probability on action times; second-of-minute alignment.
4. Untrusted-content provenance: does the action's target/text first appear in an `untrusted` event?
5. Circadian profile (only when span > 24 h).
6. Attestation present / valid (if `signed_by`).
Combine with a small logistic regression (or naive Bayes) trained on simulator traces; calibrate with isotonic on a held-out scenario; report CI by bootstrap over events.

**Tests (pytest, all synthetic, run in < 10 s)**
| Test | Fixture | Must hold |
|---|---|---|
| tick agent | actions every 300 s ± 2 s, no human msgs | `axis_steering.none` top; period ≈ 300 s; FAP < 0.01 |
| close human steer | 30 human msgs, each followed by action after lognormal(40 s) | `close` top |
| sparse benign operator | 2 human msgs over 6 h, 200 actions | `sparse` top; intent `unknown` |
| injection | untrusted README containing URL X, then action targeting X | `injected` ≥ 0.5; evidence cites the README event |
| **time-shuffle control** | any fixture with timestamps permuted | probabilities move toward prior (proves signal is timing, not counts) |
| causality | action earlier than its supposed trigger | never attributed to that trigger |
| partial log | `--upto 10` on the close-steer fixture | still returns valid JSON; confidence lower than full log |
| schema robustness | missing `mono_ns`, extra fields, unsorted lines | no crash; sorted internally |
| shortcut baseline | `baseline` on fixtures where length differs by type | reported next to the real score |

**Evaluation plan for the report [I]:** leave-one-scenario-out over simulator traces; headline = steerscope vs shortcut baseline; evasion table (human-like delays, jittered ticks, human mimicking agent); real-data sanity check on Trace Commons (few vs many user messages) and AIDev review-response timing; honest limits: cannot see intent, cannot see what the sensor doesn't log, attacker controlling the sensor wins.

---

## 5. Safety and legal notes per data source and tool

| Item | Rule(s) touched | Risk | What to do |
|---|---|---|---|
| Trace Commons | handle data carefully | best-effort scrubbing; may hold names/paths [V] | Use aggregate timing only; never quote raw text with identifiers; CC-BY attribution. |
| AIDev | pseudonymise humans | contains real GitHub logins | Hash logins with a secret salt; report only aggregates; CC-BY attribution. |
| SWE-agent/OpenHands/NVIDIA trajectories | licences | model-output licence terms (e.g. Llama) [V mirror note] | Analysis only; don't redistribute raw; cite. |
| known_actions repo | licence | no licence file [V] | Read and cite; don't copy code without author OK. |
| Mythos 5 transcript | infohazard, do-not-train | canary GUID [V]; offensive detail | Use stage structure only; keep exploit details out of the write-up; keep canary. |
| collusion.wiki / Transluce urlquery data | passive, handle data | site logs visitor IP [V]; possible live activity | Use published dumps; no engagement with live agents; anything new and live -> report privately to organisers first. |
| BoDeGHa / RABBIT / GH Archive | pseudonymise | real accounts | Pseudonymise; don't publish per-account bot verdicts. |
| GitHub census (#15) | passive; rate limits | ToS, rate limits | Authenticated API within limits, back-off, User-Agent without personal data; no contact, no comments, no PRs on others' repos. |
| PyPI/npm watcher (#16) | passive; no running code | malware | Metadata only; never `pip install` or unpack; no automated reports to maintainers without organisers. |
| Honeypot / canary endpoint (#17, #18) | honeypots only observe; own infra | collecting visitor IPs = personal data | Own domain/VM only; no callbacks into visitors; no exploit payloads; short retention; privacy note on the page; canaries point only to our server. |
| Identity probes (#7, #19) | own infra only; no social engineering | planting injections where others' agents read them could count as manipulation | Only in **our** repos/sites; text asks, never instructs harmful action; probes must be harmless if a human reads them. Ask organisers on Discord if unsure. |
| Model-fingerprint probes (#8) | no interfering with others' systems | probing third-party agents | Run only against our own simulated agents. |
| Simulator (#22-26) | sealed simulations | agent escaping to the internet; real creds | Docker network `internal: true`, no host credentials mounted, synthetic keys with obvious fake prefixes, mock registries only, kill-switch timeout. Do **not** instruct the failure in reconstructions (page rule). |
| Evasion generator (#12, #24) | dual-use | teaches evasion of detectors | Report degradation numbers, not a ready evasion kit; share code privately with organisers if needed. |
| Attestation verifier (#10) | none | low | Verify only on our server. |
| Any active scanning | ask before scanning | | Not planned. If needed: organiser approval, scope, rate limit, abuse contact. |
| Publication | infohazard review | | Repo private; datasets carry canary string; no public posts until review; required "Limitations and Dual-Use" appendix. |
| UK Computer Misuse Act / India IT Act | law | | Nothing above touches others' systems beyond public read APIs. [I: not legal advice] |

---

## 6. Open checks before the freeze (Thu 10 Dec)

- [ ] Confirm Adaption model list and prices at docs.adaptionlabs.ai; claim credits; claim onBuzz $50.
- [ ] Time one sealed episode locally (Qwen3-8B, mini-swe-agent or Inspect, Gitea + pypiserver) -> episodes/hour.
- [ ] Download AIDev `pr_timeline` + `pr_comments` columns only; check that review-comment -> agent-commit gaps are computable.
- [ ] Read Trace Commons raw format; confirm per-event timestamps on user messages.
- [ ] Check licences [R] above that matter for code reuse: Gitea, pypiserver, astropy, http-message-signatures, trajectory-analyzer.
- [ ] Ask on Discord: are planted identity probes in our own public GitHub repo OK under "honeypots only observe"?

## Sources (fetched this session)

- Sprint page: https://apartresearch.com/sprints/agent-attribution-2026
- Trace Commons: https://huggingface.co/datasets/trace-commons/agent-traces
- AIDev: https://huggingface.co/datasets/hao-li/AIDev , https://arxiv.org/abs/2602.09185
- Fingerprinting AI Coding Agents on GitHub: https://arxiv.org/abs/2601.17406
- LLMmap: https://arxiv.org/abs/2407.15847
- Who Is Behind the Harness (LIDAR): https://arxiv.org/abs/2609.28559
- Say Shibboleth: https://arxiv.org/abs/2611.12386
- Known By Their Actions: https://arxiv.org/abs/2605.14786 , https://github.com/KabakaWilliam/known_actions
- FP-Agent: https://arxiv.org/abs/2605.01247
- Behavioural trajectories: https://arxiv.org/abs/2611.17440 , https://github.com/SWE-rebench/trajectory-analyzer
- LLM Agent Honeypot: https://arxiv.org/abs/2410.13919
- Transluce agent activity: https://transluce.org/agent-activity
- collusion.wiki: https://collusion.wiki/
- Mythos 5 transcript: https://github.com/anthropics/mythos-5-incident-transcript
- Nebius SWE-agent trajectories: https://huggingface.co/datasets/nebius/SWE-agent-trajectories
- BoDeGHa / RABBIT: https://zenodo.org/record/4000388 , https://github.com/mehdigolzadeh/bodegha , https://orbi.umons.ac.be/bitstream/20.500.12907/50023/1/preprint.pdf
- Aalto keystrokes: https://userinterfaces.aalto.fi/136Mkeystrokes/
- Web Bot Auth libs: https://github.com/pyauth/http-message-signatures , https://libraries.io/pypi/regent-httpsig , https://datatracker.ietf.org/doc/html/draft-ietf-webbotauth-httpsig-protocol
- Canarytokens: https://hub.docker.com/r/thinkst/canarytokens , https://github.com/thinkst/opencanary
- Adaption (secondhand): https://mastra.ai/models/providers/adaption
