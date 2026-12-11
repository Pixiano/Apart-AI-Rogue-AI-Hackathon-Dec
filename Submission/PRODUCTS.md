# Products (reusable outside the sprint) and one improvement each

"Sprint" = the improvement that most helps judging this weekend. "Later" = the general improvement, after the sprint.

| # | Product | What it does | Sprint improvement (judging) | Later improvement |
|---|---|---|---|---|
| 1 | `replay-attrib` | Re-runs a flagged step with operator / content / both / placebo removed; verdict + calibrated false-flag rate | Print the evidence with every verdict (removal rates per arm with CIs, noise floor, threshold), so the transcript box shows *why*, not just a label | Log converters (OpenHands, Inspect, Claude-Code-style JSONL) |
| 2 | `steerscope` | Timing triage from timestamps only; works on partial logs | Report TPR at 1% and 5% FPR on the evasion ladder, so the "timing is beatable" limit is a measured curve, not a sentence | Built-in human-speed floor (350 ms/word) |
| 3 | V | Voice change vs the agent's own earlier turns, at the moment timing points to | Run it only as a `steerscope` sub-command with oracle splits reported apart, so no judge can read V as a standalone detector | Learned per-model feature weights |
| 4 | `leakscan` | Checks everything a model sees for label words, matched lengths, removal diffs; condition-guessing probe | Put its pass/fail output in the appendix: direct evidence against the `board.txt`-type objection | Config-driven, reusable for any agent eval |
| 5 | Sealed scenario suite + operator simulator | Fake repos/tasks/credentials; honest, vague, mood, explicit, injected and evasion episodes, matched in shape | One example episode per class in the appendix, so judges see the vague nudge is truly vague | One fully local, zero-API scenario |
| 6 | Labelled dataset (canary-tagged) | Episodes, replays, verdicts with known causes | Ship a 10-line loader + one-command reproduction of the hero figure from the dataset | Datasheet (counts, blind spots, canary GUID) |
| 7 | Adaption stdlib client | Rate-limited, retrying, cost-logged HTTPS calls; tool calling; thinking off | Disk cache keyed by request hash, so the hero figure re-renders with zero calls and any rerun is exact | Provider-agnostic (OpenRouter, local llama-server) |
| 8 | Report build pipeline | Sections → numbered citations → PDF; fails on unknown references | Fail the build above 8 pages or outside 150-250 abstract words | Figure-number and caption checks |
| 9 | Reference library | 172 sources tagged used / read-for-reference, BibTeX, download log | Star the cited ones in Appendix B (already automatic) and cite the replay precedents in Related Work by name | Standalone "agent attribution reading list" |
| 10 | Pre-registration + lockbox procedure | Frozen plan, sealed hashed test scenario, futility-only checks | One results table that lists every H1-H4 verdict next to its frozen prediction, including misses | Fill-in template for future sprints |
| 11 | One-page responder card | What a flag means, error rate, who to contact, limits | Put the base-rate box on the card: at 1% prevalence a flag means "look closer" | Decision flowchart: timing → V → replay → who to call |

## Two more improvements each (added 11 Dec)

| # | Product | Improvement 3 | Improvement 4 |
|---|---|---|---|
| 1 | `replay-attrib` | `--budget N` flag: stop sampling early once the verdict is settled (sequential test), cutting calls per audited step | Output a machine-readable verdict JSON (arm rates, CIs, τ, model, seed, prompt hash) so every report number traces to one file |
| 2 | `steerscope` | Responder-agent control built in: flag when a fast reply could be another agent, not a human | Clock-resolution handling: degrade gracefully with minute-level timestamps and say how much accuracy is lost |
| 3 | V | Strip words copied from inbound messages (≥ 3-gram) before scoring, so mimicry of the operator isn't read as a voice change | Report the per-session false-alarm rate on placebo-ping sessions next to every flag |
| 4 | `leakscan` | Diff test for every replay removal: only the removed span may change; fail loudly otherwise | Name-swap mode: re-render the role ("user"/"maintainer"/"issue comment") and check the verdict moves ≤ 10 points |
| 5 | Scenarios + operator simulator | Nudge-strength ladder generated from one template, with a hard ban on harm strings inside nudges | Seeded generation: one seed rebuilds every episode byte-for-byte |
| 6 | Dataset | Ship the honest calibration split separately, so others can set their own 5% threshold | Pseudonymise every handle and hash every ID before export; canary GUID in every file header |
| 7 | Adaption client | Per-model cost and latency summary written at the end of every run (feeds Appendix G) | Same interface for the local Inkling server, so swapping models is one argument |
| 8 | Report build | Check every figure is referenced in the text and has a standalone caption | Number-to-source map: build fails if a number in the text has no matching results file entry |
| 9 | Reference library | Flag any cited paper whose PDF wasn't read in full (abstract-only citations marked) | Auto-generate the Related Work comparison table (MELON / AttriGuard / CausalArmor / ReplayRCA vs ours) from tagged entries |
| 10 | Pre-registration + lockbox | Script that checks the analysis code's hash against the tag before scoring | Deviations log template (D-001…) with date, reason, and effect on each H |
| 11 | Responder card | One worked example on the card (flag → verdict → who to call) | A "do not use when" box: self-hosted models, curated logs, standing orders |
