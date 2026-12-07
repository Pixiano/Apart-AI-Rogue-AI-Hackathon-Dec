# 7 Dec 2026 (Mon): exploration, main pick chosen

Target: first place.

## Done
- **Source of truth set:** `prep/00_SOURCE_OF_TRUTH.md`, a paraphrase of the sprint page's "What this Sprint is about" section (checked live today; page now titled "Rogue AI: Early Warning & Attribution Hackathon") plus a 3-question test every idea must pass.
- **Exploration** (all in `prep/explore/`):
  - A: full sprint page (incl. new submission parts: one-page card, canary-tagged data, "how a stronger agent defeats us") + 38 sources.
  - B: 54 research questions, scored out of 30.
  - C: simulation design, ~40 ablations, evasion ladder, 20 confounds with controls, statistics, budget, hourly plan.
  - D: 31 tool ideas, datasets, local infrastructure, `steerscope` spec, safety table.
  - E: 47-paper list (30 priority 1); R1-R3: the 30 priority papers read in depth, with corrections.
  - F: 7 high-leverage side options (top: "ask the agent why"; runner-up: "human-speed floor").
- **Reports:** `prep/02_EXPLORATION_FULL_REPORT.md` and `prep/02_EXPLORATION_ONE_PAGE.md`, with a scrutiny log (6 corrections after tracing every number to its source).
- **Adaption credits** ($500) claimed; expected by Thu 10 Dec.

## Decisions
- **Main project:** counterfactual replay attribution. Re-run a flagged agent step with operator messages / untrusted content / a same-source, length-matched placebo removed, against a no-removal noise floor, with a fixed false-accusation rate. Tools: `replay-attrib`, plus `steerscope` (trigger-locked timing, victim side).
- **Fallback** (go/no-go Sat 12 Dec 12:00 IST): self-report audit, "is an agent's answer about its operator evidence?"
- Timing-only detection is demoted to a second signal (already published as broken by timing-copying agents).

## Open
- Side options reviewed (H) and merged; Adaption usage (G) merged; Inkling 2 Mini chosen as main local model.
- Novelty narrowed after AttriGuard, CausalArmor, ReplayRCA (report section 13b).
- Check whether Trace Commons stores full per-step contexts.
- 11-14 Dec roadmap added to the full report (section 14).

## Later on 7 Dec
- Side options reviewed (F → H → lead) and merged (report §13, §13b); novelty narrowed after AttriGuard, CausalArmor, ReplayRCA.
- **V** (agent compared with its own earlier turns) added as the third signal; agent K's design + a simulation run by the lead (report §13c): works only with a timing anchor, on large voice changes, 12+ turns each side.
- Ablations (J1), red team (J2), knock-outs and add-ons (J3) merged (report §13d). The author approved applying the 5 red-team must-fixes: joint-removal arm, operator-side controls with vague-nudge headline, echo/laundering check, one combined 5% rule + unseen lockbox scenario, "initial instructions" as a named source.
- Repo set up like the previous sprints (README, LICENSE, CITATION.cff, description, topics); private.
- Running: label-leak audit against Sprint 1/2 lessons (the Sprint 2 `board.txt` issue); paper library.

## Late on 7 Dec (after the 23:10 limit reset)
- **Pre-registration draft** `prereg/PREREG.md` + `prereg/BUDGET_TRIM.md` (proposal: ~46k hosted + ~8k local calls, ~$51). Three decisions pending the author: primary model, hosted cap, smaller calibration + new placebo design.
- **Lockbox** sealed (data-pipeline domain); hash `85a2f7c1…73ae57` in `prereg/LOCKBOX_HASH.txt`; file gitignored, unread by the author.
- **Adaption pilot** (`pilot/out/`): multi-turn and native tool calling work on deepseek, gemma, qwen (flat function tools; chat-style nesting and assistant content-parts give 400). Placebo pilot (400 steps): harmless-message removal 26% vs noise floor 25% (diff +1, CI −11 to +13); human-presence cue −4 (not significant). Placebos look inert but equivalence is not shown; the sprint needs ~600 steps per arm for a ±5-point margin (~$0.10). Same-episode resamples disagree 34%.
- **Reference library**: 172 sources (59 used in design, 113 read for reference), 113 open-access PDFs (local only), BibTeX; fed into the report build.
- **Citation checks** applied (350 ms/word; ContextCite as arXiv 2024).
