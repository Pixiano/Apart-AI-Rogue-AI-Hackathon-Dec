# G. What the Swarm sprint taught us about the Adaption Platform (for Agent Attribution, 11-13 Dec 2026)

Read-only review, 2026-12-07. No API was called. No key value was read or copied.

**Path short names used below**
- `SA` = `C:\Users\Dhiraj Vatsal\VatsalDaPro\Projects\Yes\Apartresearch\Swarm_Alignment_\Swarm_Alignment`
- `WT` = `SA\.claude\worktrees\wt` (this worktree is where all sprint code, logs and ledgers live; the main `SA` folder holds notes, prep and the report only)
- `LRN` = `C:\Users\Dhiraj Vatsal\VatsalDaPro\God\Learnings\Research\Swarm_Alignment_Sprint_2026\Learning.md`

"From logs" means I summed the per-call `CALL` events in `WT\results\conf\*.jsonl`, `WT\results\g2_*\*.jsonl` and `WT\results\extra\*\*.jsonl` (2,040 episode files; cached replays left out). Anything marked **estimate** is my calculation, not a measured fact.

---

## 0. Short version

- Adaption has its **own Python SDK** (`adaption==0.19.0`) and a Responses-style endpoint. Auth is a Bearer key read from the env var `ADAPTION_API_KEY`.
- Six hosted models worked. **None is a Claude/GPT-class frontier model.** The biggest is `qwen3.5-397b`. `glm-5.2` never answered (504 every time). `glm-53-flash` was not on the key.
- **Hard limit: 100 requests per 60 s per user, shared across all models.** Money was never the limit. Time was.
- Total spend: **$34.15 raw** (ledger) for about **214k hosted calls**. `qwen3.5-397b` alone was about 69% of the money.
- Thinking must be switched off with `extra_body={"reasoning": {"effort": "none"}}`. Without it, reasoning models return empty text.
- Old credits **never expire**. The dashboard showed a balance of 1,043.47 credits on 7 Nov, before most of the spend. So you can probably start probing **before** the new credits land on Thu 10 Dec. Check the balance first.

---

## 1. How Adaption was accessed

| Item | What was used | Source |
|---|---|---|
| Endpoint | `POST https://api.prod.adaptionlabs.ai/api/v1/responses` | `SA\prep\11_ADAPTION_API.md:71` |
| Auth | Header `Authorization: Bearer $ADAPTION_API_KEY`. The SDK reads the env var itself. | `SA\prep\11_ADAPTION_API.md:71`; `WT\engine\llm.py:112` |
| SDK | `from adaption import Adaption; client = Adaption()`, then `client.responses.create(model=..., instructions=..., input=...)`. Text is in `response.output_text`, usage in `response.usage` | `SA\prep\11_ADAPTION_API.md:71` |
| SDK version pinned | `adaption==0.19.0` | `WT\requirements.txt`; `SA\_local\LOG.md:440` |
| API style | Responses-style (`instructions` + `input`, `max_output_tokens`), **not** chat-completions. Nobody tested whether the OpenAI SDK works against it. Treat it as **not** OpenAI-compatible until tested. | `SA\prep\11_ADAPTION_API.md:71-72`; `WT\engine\llm.py:119` |
| Parameters you can set | `temperature` (0-2), `max_output_tokens`, `instructions`, `input`. **No `seed`.** | `SA\prep\11_ADAPTION_API.md:72` |
| Thinking off | `extra_body={"reasoning": {"effort": "none"}}`. `"minimal"` is rejected. `enable_thinking` and `thinking.type` do nothing. Default is `xhigh`. | `SA\prep\16_PLAN_V3_FIXES_APPLIED.md:371`; `SA\prep\11_ADAPTION_API.md:89-90` |
| Usage fields | `usage.input_tokens`, `usage.output_tokens`, `usage.output_tokens_details.reasoning_tokens`, and a **USD `cost` per call** | `SA\prep\16_PLAN_V3_FIXES_APPLIED.md:359`; `WT\engine\llm.py:121-123` |
| Call hygiene | Plain model ID (never `stack:<slug>`), no `tools`, no MCP or `file_search`, `store=false`, `agentic_memory=false`. `background` is not supported. | `SA\prep\11_ADAPTION_API.md:73-74` |
| Listing models | `client.models.list(type="hosted")`. What is available can differ by key. | `SA\prep\11_ADAPTION_API.md:55` |
| Units | 1 credit = 1 USD. Credits never expire. The Builder plan runs until 2027-02-06. | `SA\_local\LOG.md:161` |
| Credits received | 1,050 credits (the $500 offer plus the 50 sign-up credits, per the notes) and 3 months of the Builder plan | `SA\_local\LOG.md:58` |
| Key storage | Key exists only as the env var `ADAPTION_API_KEY`, set per shell by the owner. I found no `.env` file and no key in files. | `SA\_local\LOG.md:58`; `WT\TROUBLESHOOTING.md:9-11` |

**Client code you can reuse** (all inside `WT`):

| File | What it does |
|---|---|
| `WT\engine\llm.py` (140 lines) | The whole access layer. `Limiter` is a sliding window of 95 calls per 60 s, shared across models; a 429 pauses everyone for 60 s (lines 9-30). `Cache` is a sha256-keyed disk cache with atomic writes (lines 33-66). `Budget` + `budgeted` meter real spend from the API `cost` field, add a ×1.15 margin, and set soft/hard caps (lines 69-108). `hosted()` is the SDK call with thinking off, `max_retries=0`, `timeout=120`, retrying 429s up to 6 times (lines 111-130). `local()` is a llama-server chat-completions client with thinking off (lines 133-140). |
| `WT\bench\g1_limit.py` | Burst probe for the rate limit. It logs only 429 header names and values, never the key. |
| `WT\bench\g1_sustained.py` | 300-second sustained test through the real wrapper. Pass means 0×429 and under 5% empty replies. |
| `WT\bench\g1_api.py` | Pre-sprint per-model latency, cost and empty-reply probe |
| `WT\bench\costs.py` | Tally of the per-episode ledger CSV (raw, then ×1.15) |
| `WT\bench\g2_summary.py` | Per-run summary including the empty-reply % |
| `WT\bench\run_extra.py` | Batch driver for the extra runs, with its own soft/hard budget |
| `Swarm_Alignment_PriorWork\bench\api_timing.py` | Older timing script. It has an offline `--selftest`. Its built-in prices are placeholders ($1 / $4 per 1M), so replace them (`SA\prep\11_ADAPTION_API.md:84`). |

---

## 2. Models and prices (USD per 1M tokens)

List prices come from the docs (`SA\prep\11_ADAPTION_API.md:46-54`). The "fitted" columns are my least-squares fit of the per-call `cost` field against tokens in the sprint logs. They show what was actually billed.

| Model | List input (cached) | List output | Fitted in / out from logs | Context | Status in sprint |
|---|---|---|---|---|---|
| `deepseek-v4-flash` | 0.04444 (0.001414) | 0.13332 | 0.0444 / 0.1333 | 1,048,576 | Used. Cheap workhorse. |
| `gemma-4-26b-a4b-it` | 0.0765 (0.0425) | 0.255 | not used in runs | 256,000 | Probed only. Fastest. |
| `gemma-4-31b-it` | 0.09 (0.05) | 0.34 | 0.0852 / 0.3206 | 256,000 | Used (cross-family) |
| `qwen3.8-27b` | 0.039 (0.0039) | 1.25 | 0.039 / 1.25 | 262,144 | Used (mid). Reasoning model, so it needs thinking off. |
| `glm-5.2` | 0.104 (0.10) | 4.40 | n/a | 1,048,575 (measured; docs said 786,432) | **504 gateway timeout at 60 s on every call.** Dropped. |
| `qwen3.5-397b` | 0.55 (0.225) | 3.50 | 0.55 / 3.50 | 131,072 | Used (large) |
| `glm-53-flash` | 0.15 (0.03) | 0.50 | n/a | 1,048,576 | In the docs but **not on the key** |

Sources for status: `SA\prep\11_ADAPTION_API.md:86-90`; `SA\prep\16_PLAN_V3_FIXES_APPLIED.md:360,365,380`; `SA\_local\LOG.md:103,109,115`.

- The fits match the uncached list price for deepseek and both Qwen models. So **prompt caching did not visibly lower the bill**, even though prompts repeated a lot. Gemma came out about 5% under list. Don't plan on the cached input price.
- A "127B" model mentioned early on was never found on the list (`SA\prep\11_ADAPTION_API.md:55`).

---

## 3. Actual usage

### 3a. Totals

| Quantity | Value | Source |
|---|---|---|
| Total spend, raw API cost | **$34.15** = main ledger $27.379 + extra runs $6.767 | `WT\FOLLOW_UP.md:29`; `WT\docs\data\T9b_cost_by_run.csv:9` (TOTAL_all_runs 27.3789); `WT\results\extra\costs.csv` (my sum 6.767) |
| Dashboard cross-check | $33.79 at 18:26 on 8 Nov | `SA\_local\LOG.md:446` |
| Earlier reconciliation | Dashboard $6.53 against ledger raw $6.342; tally (×1.15) $7.294. Dashboard minus ledger is about $0.19 (billing lag plus probes). | `SA\_local\LOG.md:161` |
| Ledger gap stated in report | about $0.09; about $6.2 of pilot spend sits outside the cap | `SA\Submission\report\sections\06_5_discussion_and_limitations.html` (Limitation 12) |
| Pre-sprint probes | about 400 calls, about $0.03 | `SA\prep\16_PLAN_V3_FIXES_APPLIED.md:347` |
| Hosted calls (from logs, not cached) | **214,310** calls; 203.1M input tokens, 5.83M output tokens; summed `cost` $33.80 | logs (my sum) |
| Credit balance | 1,043.472 credits on 7 Nov 01:06 IST, before most of the spend | `SA\_local\LOG.md:161` |
| Share of credits used | about $34 of $500 (flagged as "unused money") | `LRN:16,23` |

### 3b. Per model (from logs; hosted, not cached)

| Model | Calls | Mean in / out tokens per call | Spend | Cost per call | Cost per episode (main run) | Empty replies |
|---|---|---|---|---|---|---|
| deepseek-v4-flash | 131,314 | 859 / 21.5 | $5.39 | $0.000041 | $0.0061 | 14 |
| gemma-4-31b-it | 29,761 | 905 / 24.1 | $2.52 | $0.000085 | $0.0124 | 353 (1.2%) |
| qwen3.8-27b | 23,664 | 1,205 / 44.7 | $2.43 | $0.000103 | $0.0150 | 58 |
| qwen3.5-397b | 29,571 | 1,176 / 41.8 | **$23.46** | **$0.00079** | **$0.1157** | 0 |
| local minicpm5-2b / qwen3-8b | 44,985 / 44,930 | 816 / 31; 1,052 / 31 | $0 | 0 | 0 | 0 |

Cost per episode comes from `WT\docs\data\T9_reliability_cost.csv:2-7` (main run, about 150 calls per episode). Reasoning tokens were **0** on every hosted call after thinking was switched off (logs).

### 3c. Throughput and latency

| Measure | Value | Source |
|---|---|---|
| Pure per-call latency, thinking off (short prompts, about 1k tokens) | deepseek 0.6 s, qwen3.8-27b 1.0 s, qwen3.5-397b 0.5 s, gemma-31b 1.0 s, gemma-26b 0.4 s (medians) | `SA\prep\16_PLAN_V3_FIXES_APPLIED.md:375-379` |
| Same with thinking on | deepseek 1.3-3.2 s; qwen3.8-27b 3.7-5.5 s and mostly empty replies | `SA\prep\16_PLAN_V3_FIXES_APPLIED.md:351-354` |
| Burst speed before the limit | 8-33 calls/s at 16-32 parallel | `SA\prep\16_PLAN_V3_FIXES_APPLIED.md:351-356,375-379` |
| Sustained through the limiter | 491 calls in 302 s = **97.5/min**, 0×429, 0 empty | `WT\results\g1_sustained.json`; `WT\prereg\DEVIATIONS.md:14` (D-008) |
| Real run speed | about 37.7 hosted episodes per hour at about 150 calls each, so about **5,650 calls/h**. That is exactly the limiter ceiling. | `SA\_local\LOG.md:215-262` |
| Logged `sec` per call in the main run | medians 1.6-2.6 s, but p90 39-49 s and max 131 s. These numbers **include time spent waiting in the limiter queue**, so they are not API latency (`WT\engine\runner.py` starts the timer before `call()`). | logs |

---

## 4. Limits and problems hit

| Problem | What happened | Workaround used | Source |
|---|---|---|---|
| **Rate limit** | 100 requests per user per 60 s, shared across **all** models. A cold burst of 200 got 100 OK, then 429 with `retry-after: 60` and body "Inference rate limit reached for this user; retry after 60 seconds". Bursts 10 s and 40 s later were fully blocked; one 70 s later passed. The docs publish no limit and no way to raise it. | One global sliding-window limiter at 95 per 60 s with a 5-call margin. On any 429 it pauses all hosted calls for 60 s and retries up to 6 times. After that, the main run logged **0×429**. | `WT\results\g1_limit.jsonl`; `SA\prep\16_PLAN_V3_FIXES_APPLIED.md:394,398`; `WT\engine\llm.py:9-30,125-127`; `SA\_local\LOG.md:164-348` |
| Plan did not fit the limit | The plan needed about 490k calls (about 82 h). Only about 6,000/h was possible. | Cut the n=100 cells and kept a 31 h hosted allocation (1,090 episodes, 187k calls). Ran local models in parallel. | `SA\prep\16_PLAN_V3_FIXES_APPLIED.md:397-409` |
| Reasoning models return empty text | qwen3.8-27b used up the whole output cap on thinking (29 of 32 empty at cap 256) at about 7× the expected cost. deepseek was 15% empty at cap 256. | `reasoning.effort = "none"` on every call, plus `max_output_tokens=512`. After that: 0 empty in probes. | `SA\prep\16_PLAN_V3_FIXES_APPLIED.md:360-361,371,385` |
| Residual empty replies | gemma-4-31b-it about 1-1.5% of calls; qwen3.8-27b about 0.25% | Retry once with a new sample index; report the empty rate per arm; gate at 5% | `SA\_local\LOG.md:215,225`; `WT\engine\runner.py:30-47` |
| `glm-5.2` outage | 504 gateway time-out at 60 s on every call, 4 retries over about 40 min, and again at sprint start | Dropped from the roster and disclosed | `SA\prep\16_PLAN_V3_FIXES_APPLIED.md:380`; `SA\_local\LOG.md:103,115` |
| 5xx and network errors | Logs show deepseek with 6 InternalServerError, 7 APIConnectionError and 1 APITimeoutError; qwen3.8-27b with 2 InternalServerError, out of about 214k calls | The wrapper does **not** retry these. The runner turns them into an empty reply and retries once. Rate was negligible. | `WT\TROUBLESHOOTING.md:19`; `SA\_local\LOG.md:232,268`; logs |
| No seed | Hosted runs cannot be reproduced exactly | Disk cache of every request and reply. Reruns replay from the cache at zero cost, which also made crash-resume free. | `SA\prep\11_ADAPTION_API.md:77`; `WT\engine\llm.py:33-66`; `SA\_local\LOG.md:176` |
| Ledger vs dashboard | The dashboard read 5-10% above the summed per-call cost, plus billing lag | The tally uses raw cost ×1.15 | `WT\engine\llm.py:73`; `SA\_local\LOG.md:161` |
| Credits late | The $500 had not arrived until the sprint day. The owner emailed support. | Waited. Planning relied on list prices. | `SA\_local\LOG.md:52,58` |
| Wrong Python environment | The first extra-run launch failed with no `adaption` module | Relaunched from the venv that has the SDK | `SA\_local\LOG.md:405` |
| Refusals | None recorded for Adaption models | n/a | grep of LOG and logs (no hits) |

---

## 5. What to reuse and what to change

**Reuse directly**
1. Copy `WT\engine\llm.py` as is. You get the limiter, cache, budget and `hosted()`/`local()`. It is small, standard library plus the SDK, and already battle-tested on about 214k calls.
2. Copy `WT\bench\g1_limit.py` and `WT\bench\g1_sustained.py`. Run them as the first thing when the key works, to confirm the limit is still 100/min.
3. Copy `WT\bench\costs.py` and the `costs.csv` ledger pattern: one row per episode with `time_ist,run,episode,model,calls,cost_usd`.
4. Keep the rules: thinking off on every call, temperature fixed, a cap on output, the empty-reply retry, and a soft/hard budget read from the metered `cost`.
5. `requirements.txt` pins `adaption==0.19.0`. Check that it still installs.

**Change for Agent Attribution**
1. **Cache key.** The current key is `(model, temp, cap, system, user, episode, sample)`. For replay you need the ablation ID (which context parts were removed) in the key. You also need one sample index per repeat, so identical re-asks give fresh samples (your noise floor).
2. **Message format.** `hosted()` sends a single `instructions` + `input` string. Replaying an agent step with tool calls means flattening the transcript into text, or testing whether `input` accepts a message list. That second option is **untested**.
3. **Tool calling.** The sprint never used hosted tool-calling (`SA\prep\11_ADAPTION_API.md:73-74`). For AgentDojo, either drive it with a text-action parser or test the `tools` parameter first. Also check whether AgentDojo's OpenAI-style client works with Adaption at all; this is unknown.
4. **`timeout=120` and `max_output_tokens`.** For 8k-token contexts, latency will be higher than the measured 0.4-1 s, which was at about 1k tokens. Keep 120 s. Lower the output cap to what a single action needs (for example 128-256) to bound cost on the output-heavy models.
5. **Wrap 5xx and connection errors** in the hosted retry (with backoff) instead of turning them into empty replies. In replay, an empty reply would look like a "changed action" and pollute the attribution signal.
6. **Model list.** Re-run `client.models.list(type="hosted")`. Roster and availability may have changed since November (glm-5.2, glm-53-flash).

---

## 6. Budget for the new plan (ESTIMATES)

**Assumptions (mine):**
- 8,000 input tokens and 50 output tokens per replay call. In Swarm the mean output was 21-45 tokens.
- Thinking off. List prices without caching, since caching did not show up in the bill.
- A ×1.15 margin, as in the sprint.
- Wall-clock at the measured sustained rate of about 5,700 calls/h (95/min), shared by **all** hosted models together.

### 6a. Frontier replay arm, 2,000-3,000 calls (per model)

| Model | Cost per call (estimate) | 2,000 calls | 3,000 calls | Note |
|---|---|---|---|---|
| deepseek-v4-flash | $0.00036 | about $0.85 | about $1.25 | best value; 1M context |
| qwen3.8-27b | $0.00037 | about $0.85 | about $1.30 | cheap input, but output costs $1.25/M; keep the cap tight |
| gemma-4-26b-a4b-it | $0.00063 | about $1.45 | about $2.15 | fastest (0.4 s) |
| gemma-4-31b-it | $0.00074 | about $1.70 | about $2.55 | about 1% empty replies |
| glm-5.2 (if it answers now) | $0.00105 | about $2.40 | about $3.65 | was down all of the last sprint |
| qwen3.5-397b | $0.0046 | about $10.50 | about $15.80 | largest model; 131k context; about 69% of last sprint's spend |

- **Wall-clock:** 2,000-3,000 calls take about **21-32 min** for one model. Running all six models on 3,000 calls (about 18,000 calls, about $27) takes about **3.2 h**. The limiter, not latency, sets the time.
- **Throughput check (estimate):** even at about 3 s per call for an 8k context, 16 parallel workers give about 5 calls/s. That is above the 1.6 calls/s limit, so you stay limit-bound.
- **The local arm** (about 10k calls) costs nothing and does not touch the hosted limit. Run it in parallel, as in Swarm.

### 6b. AgentDojo suite run (rough estimate)

- **Size:** about 97 user tasks and 629 injection cases (`3_Agent_Attribution\prep\explore\D_tools_data_infra.md:114`), so about 726 runs.
- **Assumptions:** about 5 model calls per run, about 6k input and 100 output tokens per call. That gives about 3,600 calls and about 22M input tokens.

| Model | Cost per full suite (estimate) | Wall-clock at 95/min |
|---|---|---|
| deepseek-v4-flash | about $1.10 | about 40 min |
| gemma-4-31b-it | about $2.40 | about 40 min |
| qwen3.5-397b | about $16 | about 40 min |

- **Cross-check:** your notes put a full suite at about $35 on GPT-4o (`3_Agent_Attribution\prep\explore\R2_papers_read.md:150`). That is the same order of tokens, so these numbers are plausible.
- **Caveat:** Adaption tool-calling is untested (see section 5, item 3). This estimate only holds if AgentDojo can run against Adaption at all.

### 6c. What this means

- **Money is not the constraint.** All six models on 3,000 replays plus three AgentDojo suites cost roughly **$50 (estimate)**, well under $500. The real constraint is the **100/min shared limit**, which caps you at about 5,700 hosted calls/h for the whole project. Plan hours, not dollars. Start hosted runs early and keep them running.
- **Best value:** `deepseek-v4-flash` (cheapest, reliable, 0 reasoning tokens with thinking off). Next is `gemma-4-26b-a4b-it` (fast), then `qwen3.8-27b` (only with thinking off). Use `qwen3.5-397b` as the "largest available" arm. It costs about 13× deepseek per call but is still cheap in absolute terms.
- **Label it honestly.** None of these is a Claude/GPT/Gemini-Pro frontier model. In Swarm the sprint learnings counted "no frontier model" as a gap (`LRN:22`). If the plan says "frontier arm", either call it "largest open model on Adaption" or budget a real frontier API separately.
- **Before Thu 10 Dec:** the old balance (1,043 credits on 7 Nov, minus about $34 spent; credits never expire) may still be usable. If the old key still works, run `g1_limit.py`, `g1_sustained.py` and an 8k-context latency and cost probe now, so the sprint starts with measured numbers.
