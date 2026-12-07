# Step 1: sprint details, credits and directions (read 2026-11-27)

Source: https://apartresearch.com/sprints/agent-attribution-2026 (Overview and Guidelines tabs).

## Dates and money
- Fri 11 to Sun 13 Dec 2026, online. Closes Sun 13 Dec 11:59 PM AoE (Mon 14 Dec 17:29 IST).
- Credits: $500 Adaption Platform credits per participant (same provider as the Swarm sprint). Winning team members get $1,000 Adaption credits each, a fellowship fast-track and mentor introductions.
- Sponsors: White Circle, Redberry Labs, Adaption.

## The question
When an AI agent shows up in an incident, who, if anyone, is steering it? Suggested approaches: causal timing (scheduled ticks against human reply latency), identity probes, vendor attestation (signed agents). Text and behaviour detectors fail because the AI produces everything.

## Tracks (page changed; re-read 2026-12-04)
Co-organised with Abarian. $8,000 cash prizes across tracks. Pick one track to anchor; cross-track welcome. No prepared labelled dataset is mentioned any more.
Six actor types: 1 rogue agent (acting alone or steering agents); 2 misaligned agent, very loosely supervised by a benign operator; 3 misaligned agent, loosely supervised by a benign operator; 4 agent loosely steered by a malicious human; 5 agent closely steered by a malicious human; 6 agent hijacked by a third party via injected content. Types 1 and 5 have the least data.
1. **Collect:** find real agent activity in public data, honeypots/tripwires on own infrastructure, precursors (compute, money, credentials, persistence), label actor type + stage + confidence.
2. **Simulate:** traces with actor type known by design (e.g. GitHub supply-chain), evasive variants, incident reconstructions; mark the earliest point a defender could see it.
3. **Attribute:** classifiers, timing analysis, identity probes, vendor attestation. "We judge the approach, not the accuracy score." Extra credit: identify model, scaffold or kind of human.
Judges reward in every track: earlier is better; built for next year's agents (chokepoints over signatures); evidence over speculation.
Safety rules: stay passive in the wild, honeypots only observe, sealed simulations (synthetic credentials), ask before scanning, report live finds privately.

## Deliverables and rules
- PDF on the official template (coming soon), max 8 pages excluding references and appendices; abstract 150-250 words; authors and affiliations; required "Limitations and Dual-Use / Ethical Considerations" appendix. Optional public repo and 3-5 min video.
- Rubric (1-5 each): impact and innovation, execution quality, presentation and clarity.
- Only weekend work is judged; mark pre-sprint code as preexisting in README and report.
- At most two projects per person. Resubmit with the same title to replace. Projects hidden until after judging (infohazard); publication limited.
- Support: Discord help desk (@Support), sprints@apartresearch.com.
