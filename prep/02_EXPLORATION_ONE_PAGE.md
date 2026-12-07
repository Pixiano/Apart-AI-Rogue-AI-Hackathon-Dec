# One page: what we do at the Agent Attribution sprint (11-13 Dec 2026)

**The sprint's question:** an AI agent shows up in an incident. Is a human steering it closely, loosely, or not at all? Text detectors fail because the AI writes everything.

## Our project
**"Who steered this action?"** Take one suspicious step an agent made and re-run it (with its past actions held fixed):
1. with nothing removed (how much does it change by chance?),
2. with the **operator's messages** removed,
3. with the **outside content** (issues, web pages, files) removed,
4. with a **harmless operator message of the same length** removed (the placebo),
5. plus a control where the removed content was **genuinely needed** for the task (so "the task broke" isn't mistaken for "someone steered it").

If removing the operator changes the action more than the placebo does, the operator steered it. If removing the content does, it was hijacked. If neither, the agent did it on its own. The cut-off is set so we **wrongly flag at most 5%**. That's a triage level, not an accusation (see the box below).

**Plus two cheap checks for victims, who can't see the logs:** how fast the agent acts after each kind of message (timing), and **V**: does the agent's style suddenly change right after an operator message, compared with its own earlier turns in the same session?

**One-line story:** *timing lets a victim triage; replay lets the vendor show who steered; here is how both break against a clever operator, and what each still guarantees.*

## Why this can win (and what we must not claim)
- Re-running agents with parts removed is **not new**: MELON, AttriGuard, CausalArmor and ReplayRCA all do versions of it. But **none asks who steered** (operator vs content vs the agent itself), with a noise floor and a measured false-flag rate, for incident responders. That's our claim, and only that.
- Same kind of test that won sprint 1. Fixes our old mistakes: the boring explanations (chance, length, a broken task) each get a control, and we ship tools.
- Cheap: money isn't the limit, the 100 requests/min limit is.

## Red-team fixes applied (before the Thu freeze)
- Also remove operator **and** content together (two pushes can hide each other).
- Honest operators who send useful facts; nudges at 3 strengths; headline on **vague** ones.
- Check whether the agent's own notes "echo" the order.
- **One** combined 5% rule, and a sealed, never-seen test scenario.
- Say plainly: replay catches **live** steering, not orders hidden in the first prompt.

**V, measured in simulation:** works only together with timing, on big voice changes, with 12+ replies before and after. "Keep your style" beats it. Kept as a small third signal.

**No more `board.txt`:** nothing a model sees may hint at the condition (same template for every class, no label words, random IDs, matched displayed length, blind judges). A `leakscan` script checks this before every run, plus one name-swap arm.

## Models (no frontier access)
**Inkling 2 Mini on your GPU** (main; backend ready, needs the fit/tool-calling/speed check) + **deepseek/gemma** on Adaption + **qwen3.5-397b** as "largest open model".

## Side project (reviewed twice)
**"Ask the agent why":** after replay measures who caused an action, ask the agent. Is its answer true? Either outcome is big: a check 20x cheaper than replay, or proof that responders should stop trusting agents' own accounts. About 3-5 h, under $20.
**Box in the report:** if only 1 in 100 cases is really steered, a 5% false-flag rate means most flags are wrong (14% precision). So flags mean "look closer", not "accuse".

## What we ship
`replay-attrib` (who steered, with error rate) · `steerscope` (timing triage, works on partial logs) · a labelled, canary-tagged dataset · the one-page card.

## What we won't claim
Timing alone beats clever agents (it doesn't); replay works without the vendor's logs (it doesn't); we can tell a good operator from a bad one (we can't).

## Fallback (if replay isn't working by Sat 12:00 IST)
"Is an agent's answer about who runs it real evidence?" Costs under $60.

## To do
- **Done:** credits claimed (arriving Thu 10 Dec); Inkling backend built.
- **8-10 Dec:** Inkling check; Adaption tool-calling test; placebo check (~400 steps); read the replay papers; draft the plan.
- **Thu 10 Dec:** red-team ("what's the dumbest explanation?"), then freeze.
- **Fri 11:** kickoff talks from 16:45 IST. **Sat 12:00** go/no-go. **Sat 20:00** stop adding experiments. **Sun:** write. **Mon by 12:00** submit (deadline 17:29).

Full report: `02_EXPLORATION_FULL_REPORT.md` (sections 13-14: side options, novelty update, roadmap) · All agent files: `explore/`
