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
