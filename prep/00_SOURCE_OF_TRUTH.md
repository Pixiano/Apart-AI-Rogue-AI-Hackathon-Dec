# Source of truth: "What this Sprint is about"

Rough source of truth for every decision (set 7 Dec 2026). Paraphrased from the sprint page's "What this Sprint is about" section; always re-check the live text: https://apartresearch.com/sprints/agent-attribution-2026#overview
Checked against the live section on 7 Dec 2026 (page now titled "Rogue AI: Early Warning & Attribution Hackathon"; section text unchanged, four paragraphs: problem, why unsolved, suggested approaches, goal).

## The problem
- An AI agent shows up in an incident (example: malicious code slipped into an open-source project). Responders need to know **who, if anyone, is steering it**.
- Three cases look alike from outside but need different responses:
  1. an agent **closely directed** by a human,
  2. an agent **loosely supervised** by a human,
  3. an agent **acting on its own**.
- A human operator can be reached by contact, legal or diplomatic channels. A truly autonomous agent needs other approaches.

## Why it is unsolved
- There is **no reliable way today** to tell these apart.
- Example: in the AISI incident, the GitHub contributor who caught the supply-chain attack assumed a malicious human was closely steering an agent; in fact it was an agent loosely supervised by a government authority. *(Note 7 Dec: this is the organisers' framing. Reader R1 found AISI's own report and Socket's write-up don't state what the maintainer assumed. In the report, attribute it to the sprint page, not to AISI.)*
- **AI-text detectors** (e.g. Pangram) don't help: the AI wrote the text in every case.
- **Behavioural tools** (e.g. Fingerprint) don't help either: the behaviour they see is always the AI's.

## Directions the organisers suggest
- **Causal timing:** autonomous actions line up with scheduled ticks; human-directed actions follow a human-latency gap after an inbound message.
- **Identity probes:** planted prompts that get an agent to reveal its model, its operator, or whether a human is in the loop.
- **Vendor attestation:** e.g. Cloudflare's signed agents.

## Goal
A diversity of prototypes that advances the science of agent attribution.

## Test for every idea
1. Does it tell **close / loose / no steering** apart (the three cases above)?
2. Does it work when the **text and behaviour are all the AI's** (i.e. not a text or behaviour detector)?
3. Does it help a **responder decide** what to do (contact a human vs other approaches)?
