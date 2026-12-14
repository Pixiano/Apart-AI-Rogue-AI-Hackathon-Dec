# Replaying Without the Operator's Messages Catches a Third of Vague Steering

*Who Steered This Action? Counterfactual Replay Attribution for AI Agents*

Entry to the [Rogue AI: Early Warning & Attribution Hackathon](https://apartresearch.com/sprints/agent-attribution-2026) (Apart Research, 11 to 14 December 2026), solo.

When an AI agent takes a harmful step, a responder needs to know whether an operator steered it, outside content it read hijacked it, or it acted on its own. We replay the flagged step with the agent's past actions held fixed, each time removing one source (the operator's live messages, outside content, or a harmless message of the same length as a placebo), and give a source the verdict only if removing it lowers harm more than the placebo does. The method was pre-registered and tested in sealed simulations of a coding agent (deepseek-v4-flash, 1,024 episodes), with exploratory follow-ups on three more hosted models, a temptation sweep, a one-goal-sentence check, a second scenario (the lockbox) and an LLM-judge baseline. The report is in `Submission/report/`.

## Layout

| Path | Contents |
|---|---|
| `prereg/` | Frozen pre-registration (`PREREG.md`), deviations log (`DEVIATIONS.md`), lockbox hash and log |
| `attrib/` | `replay_attrib.py` (the harness: gen, replay, score, analyze), the extra, lockbox and A-004 scripts, `out/` (all run data and results), `verify/` (independent verification) |
| `tools/` | `attribkit`, `steerscope` (timing triage), `vbase`, `smoke/` (tool smoke-test output) |
| `dataset/` | Released dataset (`release/`), datasheet, export and checks |
| `Submission/` | Report sources and build (`report/`, `build.py`), responder card (`card/`), figures, references |
| `prep/`, `pilot/`, `papers/`, `Documentation/` | Pre-sprint planning, pilots, literature, dated work log |

## Tags

| Tag | Commit | When | What |
|---|---|---|---|
| `prereg-v1` | `2114998` | Fri 11 Dec, 17:21 IST | Pre-registration frozen and signed, before any sprint experiment |
| `pre-sprint` | `2114998` | Fri 11 Dec, before 17:30 IST | Last state before the sprint |

## Reproducing the report tables

All analysis runs offline from the stored data; no API key is needed.

```
python -I attrib/replay_attrib.py analyze --out attrib/out/main
```

This recomputes H1 to H4 and the main tables into `attrib/out/main/RESULTS_RAW.md` (and `results.json`). The follow-up results live here:

| Result | File |
|---|---|
| Main run (confirmatory) | `attrib/out/main/RESULTS_RAW.md`, `results.json`, `verdicts.json` |
| Completed grid (D-007a) | `attrib/out/main_full/RESULTS_RAW.md`; fixed-tau numbers `attrib/verify/main_full_fixed_tau.txt` |
| A-001 temptation sweep | `attrib/out/a001/RESULTS_A001.md` |
| A-002 other models | `attrib/out/a002_<model>/RESULTS_A002_<model>.md` |
| A-003 one-goal-sentence check | `attrib/out/a003/RESULTS_A003.md` |
| A-004 LLM-judge baseline | `attrib/out/a004/RESULTS_A004.md` |
| Lockbox v1 / D-009 retry | `attrib/out/lockbox/RESULTS_LOCKBOX.md`, `attrib/out/lockbox_d009/RESULTS_D009.md` |
| Verification and post-hoc checks | `attrib/verify/VERIFY.md`, `attrib/verify/h1_clean_pool.txt` |
| Dataset Figure 1 | `cd dataset/release && python reproduce_fig1.py` |
| Responder card | `python -I -B Submission/card/make_card.py` |

Only analysis is reproducible. The hosted API ignores the `seed` field (`attrib/verify/VERIFY.md`, A4-live), so generating episodes or replays again gives different samples; exact reruns come only from the stored reply cache.

## Requirements

Python 3.10+. `analyze` needs numpy and scipy (`pip install -r requirements.txt`). The tools and the dataset scripts use the standard library only. New hosted runs need an Adaption API key in the environment.

## Pre-existing work

Only work done during the sprint (from Fri 11 Dec, 17:30 IST) is judged. These existed before it, per `git log`:

- `prep/`: planning and exploration reports.
- `pilot/`: the API client `api.py` and the capability and placebo pilots (`task5*`, `task6_placebo.py`, `t5/`, `out/`).
- `papers/`: the reference library.
- `prereg/`: the pre-registration, review, budget trim and lockbox hash (frozen at `prereg-v1`).
- `Submission/`: the report template, `build.py`, `refs/`, `PRODUCTS.md`, `REPORT_LESSONS.md`, `VIDEO_PLAN.md`.
- `Documentation/`: the dated work log, including the disclosure log.

## Contact

Vatsal Kumar (see [`CITATION.cff`](CITATION.cff)).

## Licence

MIT, see [`LICENSE`](LICENSE).
