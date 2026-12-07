<p align="center">
<img alt="status" src="https://img.shields.io/badge/status-pre--sprint%20planning-lightgrey">
<img alt="visibility" src="https://img.shields.io/badge/repo-private%20until%20judging-red">
<img alt="code license" src="https://img.shields.io/badge/code-MIT-blue">
</p>

# Who Steered This Action? Counterfactual Replay Attribution for AI Agents (working title)

Entry to the [Rogue AI: Early Warning & Attribution Hackathon](https://apartresearch.com/sprints/agent-attribution-2026) (Apart Research, 11 to 13 December 2026, online), solo. Author: Vatsal Kumar, independent researcher.

**Status:** pre-sprint planning only. No experiment code, runs, data or results exist yet. This file will be updated as the sprint progresses.

## About the event
- **When:** Friday 11 to Sunday 13 December 2026, online.
  - **Start:** Fri 11 Dec 2026, 00:00 AoE = **Fri 11 Dec, 17:30 IST** (assumed start; check the Schedule tab) (kickoff talks from 16:45 IST).
  - **End (submission deadline):** Sun 13 Dec 2026, 11:59 PM AoE = **Mon 14 Dec 2026, 17:29 IST**.
  - Times in this repo are IST unless marked AoE.
- **Theme:** when an AI agent shows up in an incident, who, if anyone, is steering it: a human closely, a human loosely, or nobody?
- **Tracks:** Collect, Simulate, Attribute.
- **Output:** a research report (PDF, official template, max 8 pages) with a required "Limitations and Dual-Use / Ethical Considerations" appendix, plus optional code and a short video.

## Research question

Take one suspicious step an AI agent made. Was it steered by its **operator**, hijacked by **outside content** (issues, web pages, files), or did the **agent** do it on its own? Text and behaviour detectors cannot tell, because the AI wrote and did everything in all three cases.

## Planned design

Not frozen yet; the plan is frozen on Thu 10 Dec (see "Pre-registration and tags").

- Re-run the flagged step with its past actions held fixed: (1) nothing removed (noise floor), (2) operator messages removed, (3) outside content removed, (4) a harmless operator message of the same length removed (placebo), (5) a control where the removed content was genuinely needed for the task.
- If removing the operator changes the action more than the placebo does, the operator steered it; if removing the content does, it was hijacked; if neither, the agent acted on its own. The cut-off is set so at most 5% of unsteered steps are wrongly flagged. A flag means "look closer", not an accusation.
- A cheap victim-side check that needs no logs: how fast the agent acts after each kind of message.
- Models: Inkling 2 Mini (open-weight MoE, 26.4B total / 3.4B active) run locally as the main model, plus hosted open models; no frontier access.
- Planned tools: `replay-attrib` (who steered, with error rate) and `steerscope` (timing triage on partial logs).
- **Fallback** (go/no-go Sat 12 Dec, 12:00 IST): is an agent's own answer about who runs it real evidence?

Details: [`prep/02_EXPLORATION_ONE_PAGE.md`](prep/02_EXPLORATION_ONE_PAGE.md) and [`prep/02_EXPLORATION_FULL_REPORT.md`](prep/02_EXPLORATION_FULL_REPORT.md).

## Repository layout

| Path | Contents |
|---|---|
| `prep/` | Work before the sprint: `00_SOURCE_OF_TRUTH`, `01_SPRINT_DETAILS`, roadmap and lessons, `02_EXPLORATION_*` reports |
| `prep/explore/` | Exploration files: sprint page and literature, question map, design, tools and data, paper list and readings, side options, repo conventions |
| `Documentation/2026/` | Dated work log, one folder per day (`YYYY-MM/YYYY-MM-DD/`), each with `00_SUMMARY.md`; `01_DISCLOSURE_LOG.md` marks pre-sprint work |
| `Documentation/general/` | Notes not tied to one day: layout and conventions |
| `papers/` | Literature (PDFs are kept locally and not tracked) |
| `_local/` | Private decisions and verbose log, never published |
| `CITATION.cff`, `LICENSE` | Citation metadata, licence |

Code, data and results directories will be added when they exist.

## Pre-registration and tags

The plan is frozen before any experiment runs, and each step is marked by an annotated git tag:

| Tag | When | What |
|---|---|---|
| `prereg-v1` | Thu 10 Dec (plan freeze) | The frozen plan, before any experimental run |
| `pre-sprint` | Fri 11 Dec, before 17:30 IST | Last state before the sprint: planning, reading and setup only |
| `submitted` | Mon 14 Dec, at submission | The submitted version |

None of these tags exist yet.

## Prior work and disclosure

Only work done during the sprint weekend (Fri 11 to Sun 13 Dec 2026) is judged. Everything before the sprint start is planning, reading and infrastructure setup only (a local inference backend for the main model), recorded with dates in [`Documentation/2026/2026-12/2026-12-07/01_DISCLOSURE_LOG.md`](Documentation/2026/2026-12/2026-12-07/01_DISCLOSURE_LOG.md). Any earlier or reused work will be marked as pre-existing here and in the report.

## Note

The author may introduce deviations from the plan during the sprint. Every deviation will be logged and clearly labelled, so planned and unplanned work stay easy to tell apart.

## Infohazard and privacy

Apart hides hackathon projects until judging is over and limits publication, because attribution and evasion work can help attackers. This repository is **private** and stays private until judging ends and publication is allowed. Any released data will come from sealed simulations with synthetic credentials, be canary-tagged, and contain no live targets. Private notes stay in `_local/`, which is never committed.

## Ethics and dual-use

The work aims to help incident responders decide who to contact, not to accuse anyone. Simulations are sealed; nothing is run against real systems or people. A limitations and dual-use appendix will accompany the report, including how a stronger agent or operator could defeat each method.

## Citing

See [`CITATION.cff`](CITATION.cff) (placeholder until submission).

## Contact

vatsal8599@gmail.com

## Licence

MIT, see [`LICENSE`](LICENSE).
