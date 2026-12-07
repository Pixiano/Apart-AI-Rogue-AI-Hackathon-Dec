# How to run a research sprint (Apart and similar)

My own 7-step order of work, written down on 9 Nov 2026. Short copy: `C:\Users\Dhiraj Vatsal\.claude\RESEARCH_SPRINT_ROADMAP.md`. Each step below adds what actually happened in my first sprint and what to do differently. That sprint was the AI Collusion Research Sprint, 23-25 Oct 2026: solo, one RTX 5060 Ti 16 GB, $50 of hosted credit, **top 10% of 390+**.
Full comparison with the winners: `God\Learnings\Research\AI_Collusion_Sprint_2026\Learning.md`.

**Revised 4 Dec 2026** with the second sprint: Swarm Alignment Hackathon, 6-8 Nov 2026, solo, 1,530 confirmatory episodes, $34.15 of $500 credits, **top half of 437, not top 5** (`God\Learnings\Research\Swarm_Alignment_Sprint_2026\Learning.md`). Each step now has a "Sprint 2" line. Rigor went up in sprint 2; placement did not, because the same three things were missing: a lookalike-killing control as the headline, a question that changes a decision, and a tool.

Typical timeline: steps 1-6 happen in the days before the sprint, and step 5 is frozen the night before. Step 7 is the sprint weekend. Steps 8-9 come afterwards.

---

## 1. Credits, rules and the questions provided

**Do:** read the whole sprint page, every tab (overview, guidelines, resources, talks, submission form). Write down:
- Compute credits: how much, which models, how to claim them, the deadline to claim. **Claim on day 0.**
- Rules: is prior work allowed if disclosed, are AI tools allowed, team size, page limit, required sections (ethics or limitations appendix, LLM-usage statement).
- The judging rubric. Apart scores Impact and Innovation, Execution Quality, and Presentation and Clarity, 1-5 each.
- The suggested questions and tracks, plus the report template and any starter repos (check their licences).
- The deadline, converted to my time zone (AoE = IST + 17.5 h).

**Sprint 1:** I read the page on 21 Oct. The template, the rubric, the 8-page maximum and the ethics appendix only turned up on a second read on 22 Oct. I planned local-only compute, then learned about the $50 credit mid-sprint. After that the work "suddenly became about the credits", and the credit ran out in the middle of a cell on Sunday (21 of 25 branches done). The three starter repos had no licence, so I used none of their code.

**Sprint 2:** credits were claimed early this time, but I spent $34 of $500 (own cap $150). Money never bound; time and the 100 requests/min limit did. A frontier model and the file-name arm the reviewer asked for were both affordable.

**Checklist**
- [ ] Every tab read; rubric, page limit and required sections copied into a `00_BRIEF.md`
- [ ] Credits claimed, and the budget written as calls per dollar
- [ ] **Budget the money as well as the time:** if under a fifth of the credits are planned, add the arm a reviewer would ask for (frontier model, name swap)
- [ ] Rate limits written down next to the budget
- [ ] Hardware and local models listed, with speed measured (one game or one sample, timed)
- [ ] Disclosure log started: what is pre-sprint and what is sprint work

## 2. Explore research questions myself

**Do:** list 5-10 candidate questions from the brief. For each one, note who would change a decision if it came out either way. Ask the AI agents to pitch and argue over ideas, but I pick.

**What the winners showed:** four of the top five asked *"is this evidence of collusion actually evidence?"* They broke or built a detector or audit. Questions that test a published tool or claim rank above "what happens if we change X". Pick 2-3 rare angles up front. About 20 other entries asked my replacement question, and at least 8 got the same null.

**Sprint 1:** two agents debated and I chose cartel turnover (does a cartel survive a model swap?), with a "plus-factor detector" as the fallback. In hindsight, the fallback was the winning genre.

**Sprint 2:** again a "what happens if" behaviour question (does a peer hint make agents open a shared file?). Missed this learning twice. The winner titles (from titles only; reports unpublished) each name a system failure, and at least three promise a fix or boundary, e.g. rank 5 "Read-Only Is Not Isolation: Measuring and **Closing** Shared-State Channels".

**Checklist**
- [ ] **Not a behaviour question.** The chosen question must change a defence, a tool or a published claim
- [ ] For each candidate: what result would surprise people, and who acts on it?
- [ ] At least one "audit a detector, benchmark or claim" option on the list
- [ ] Is there a lookalike explanation I could rule out and make the headline?
- [ ] Is my angle rare in the field (number of firms, number of models, positive control, a novel arm)?

## 3. Rough plan and timeline, with compute estimates

**Do:** a phased schedule with a go/no-go gate and a fallback rule. Do the compute maths **before** choosing the design:
- Calls per sample × samples per cell × cells = total calls. Then hours on the local GPU and dollars on credits.
- **Choose a cheap unit so each cell can reach 30+ samples (ideally around 100).** Use short games, single-call episodes, or replays from a saved checkpoint. Rank 4 ran 100-150 seeds per arm for $4.35 in total.
- Local small models for volume; credits only for the 2-3 arms that matter, the confirmatory arm first.

**Sprint 1:** I had a schedule, a gate and a fallback. But the unit was a 60-round, three-firm game, so my cells were n = 5-20 (4-5 in most ablations). The gate slipped from 3 pm to 7 pm. In the pilot only 1 of 5 local models formed cartels. The server was killed three times for low memory, and one reply took 83 seconds when the GPU was full.

**Sprint 2:** the cheap unit worked (50 per key cell, 1,530 episodes). But the sharper design (slow collapse) was found after the freeze and left as a follow-up. **Pilot for the regime, not only for the gates:** check *when* the interesting event happens and tune the world so it can matter, before freezing.

**Checklist**
- [ ] Pilot checks the regime (when does the event happen?), not only pass/fail gates
- [ ] Calls-per-sample estimate written down and timed on the real hardware
- [ ] Every primary cell reaches n ≥ 30 within budget, or the design changes
- [ ] Credit plan: which arms, in what order, and what happens when it runs out
- [ ] Model pilot done before the sprint (does the behaviour even appear?)

## 4. 20-30 papers: collect, AI analysis, my analysis, compare, revise the plan

**Do:** collect 20-30 relevant papers. Have agents summarise them, read the key ones myself, compare the two readings, then revise the plan. Look especially for:
- The closest prior work, so I can state the gap in one sentence.
- Methods worth borrowing (controls, statistics, metrics).
- **Known confounds in my metric.**
- The detection and audit literature, even when my question is about something else.

**Sprint 1:** I read 6-7 papers (Keppo et al. was the closest: fixed heterogeneity, not mid-run replacement). The reading did change the harness: agents weren't told the number of rounds, and I added sanity checks. But 7 is well short of 20-30, and my related work had 9 references against rank 4's 43.

**Checklist**
- [ ] 20+ papers listed; 5-7 read properly; the gap stated in one sentence
- [ ] For my main metric: how have others measured it, and what did critics say?
- [ ] Plan revised and the changes noted, before the freeze

## 5. Final pre-registration draft, frozen the night before (or that morning)

**Do:** freeze the plan with a git tag. It must contain:
- **Hypotheses with numeric predictions.** Each one gets a verdict later, misses included. Rank 1 reported its own failed prediction and still won.
- **The novel arm.** The interesting idea goes in the frozen plan, not in a later deviation.
- **Outcomes split by actor.** For example: the incumbents' index, the newcomer's index, the transaction price and profits.
- **A mechanical baseline row.** What does a trivial agent score? (My reviewer's point: a newcomer pricing at the floor alone cuts a 3-firm average by about a third.)
- **A smallest effect of interest and an equivalence test for nulls**, plus a power line.
- **A small confirmatory family with correction** (Holm). Everything else is labelled exploratory.
- **Positive and negative controls** (a sham or placebo arm).

**Sprint 1:** the pre-registration was drafted on 22 Oct and tagged prereg-v1, covering the game, gate, branches and outcome. But 121 of 139 commits came after the freeze, with about 30 logged deviations. The best result (messages cut plus a fresh copy) came from an arm added after the freeze. The plan had no numeric hypotheses, no per-firm outcomes and no equivalence margin.

**Sprint 2:** fixed most of this: predictions P1-P5 with verdicts, margins, a tagged and hashed pre-registration, Holm family, sham and denial controls. Still missed: the file name `board.txt` suggested the channel, my own "told" cell hinted at it, and it stayed a side cell. The reviewer found it. **Same failure as sprint 1.**

**Checklist**
- [ ] Numeric predictions, per-actor outcomes, baseline row, equivalence margin, correction
- [ ] The novel arm is inside the freeze
- [ ] **Red-team before freezing (dated item):** ask a hostile reader "what is the dumbest explanation of the headline?" Every answer gets an arm, or the claim is narrowed. Nothing freezes without this
- [ ] The control that kills that explanation is the **headline** comparison, not a side cell
- [ ] **The tool is decided at the freeze:** what a defender can run at the end (detector, check, closed channel)
- [ ] Tag pushed; a deviations log started with dates

## 6. Explore more if there is time

**Do:** YouTube talks, Reddit, Hugging Face, GitHub, and the sprint's own talks, Discord and starter repos. Look for tools that save build time, and for what other teams are likely to do, so I can avoid it.

**Sprint 1:** I chased the CoopEval lead (read it, wrote an analysis) and wrote a 12-item ablation list. That list then pulled me away from the frozen plan. **Extras go in a parking lot, not the plan.**

## 7. Begin the plan (the sprint itself)

**Order:**
1. Write a "begin" marker with the time. Build the harness with tests (rules, metric, parsing) on a fake model first.
2. Sanity checks, then the pilot gate.
3. **Primary cells to full n first.** Check the baseline row the moment data lands.
4. Queue overnight runs on the local GPU; use credits for the confirmatory replication.
5. Saturday evening: rerun one surprising result on fresh seeds with a written prediction. **Stop adding arms.**
6. Sunday: write. One story, one hero figure, one real transcript box, an objections section, a reusable checklist or protocol, about 7 pages. Ablations go to the repo.
7. Before submitting: map every number to its source, rebuild from a clean clone, and put the long abstract in the form. My 108-word form abstract scored far below the full report.

**Daily habits:** a day folder with `00_SUMMARY.md` every day; the disclosure log; label results as preregistered, fixed before outcomes, or exploratory.

**Sprint 2:** one story this time, but the report ran 10 pages plus a 15-page supplement, and the transcript examples sat in appendix H with no objections section in the main text. **Transcript box and objections section go in the main text; respect the page cap.**

**Sprint 1:** began Fri 13:15 IST. The pilot gate passed on gemma only. Overnight runs produced the main swap study. A hosted model was added on Saturday, the credit ran out on Sunday, and I played the human-firm games (8 of 9 won). I submitted on Monday, a few hours before the deadline. The paper read like a lab notebook: 12 ablations, and nobody praised the writing.

## 8. After submitting

- Read the reviews within a day and summarise them: praise, concerns, what to test.
- **Run the follow-up the reviewers ask for** using the existing data (no new calls), and link it at the top of the README. My follow-up showed the incumbents fell almost as much as the average and lost about 30% of profit. It answered the main criticism, but it belonged in the paper.
- When results come out: compare with the top 5 (`Learning.md`), update the lessons, and note the result.
- Make the video or write-up while it's fresh (no made-up story, no reviewer text on screen).

## 9. Carry forward

- Before the next sprint, read this file, `Learning.md` and the last sprint's lessons file.
- Update this file with anything new. Keep the 7 steps as the spine.

---

### One-page version

1. Read every tab; claim credits on day 0; copy the rubric and page limit; budget money, not only time.
2. List 5-10 questions; pick one that changes a defence, tool or claim (not a behaviour question).
3. Do the compute maths first; cheap unit so each cell reaches n ≥ 30; pilot for the regime.
4. Read 20-30 papers, including the detection literature and critiques of my metric; revise.
5. Red-team, then freeze: numeric hypotheses, baseline row, margins, the novel arm, the lookalike-killing control as headline, and the tool.
6. Explore extras into a parking lot, not the plan.
7. Primary cells first, stop adding arms by Saturday evening; one story, one figure, transcript box and objections in the main text.
8. Answer the reviewers with a follow-up; compare with the winners.
9. Update this file.

**One line from both sprints:** twice a judge found the boring explanation inside my headline. Go looking for it first, and build the thing that rules it out.

---

# Sprint 3 (Agent Attribution, 11-13 Dec 2026): what to apply

From Swarm `Learning.md` section 6 and the scorecard (sprint 1's 11 learnings in sprint 2: 3 fixed, 1 mostly, 4 partly, **3 missed: lookalike control as headline, decision-changing question, instrument**).

| # | Apply | Roadmap step | Fixes |
|---|---|---|---|
| 1 | **Shortcut baseline as the headline control:** a classifier on log length, timestamp format or scenario ID, shown next to every real score | 5 | Missed twice: lookalike in headline |
| 2 | **Leave-one-scenario-out** as the primary split, if the data allows | 3, 5 | Shortcut learning across scenarios |
| 3 | **Tool:** the classifier as a command that scores a log and reports its confidence | 5, 7 | Missed twice: no instrument |
| 4 | **Fix side:** the detector, the cheap evasion that breaks it (e.g. human-like delays), and what restores it | 2, 5 | Missed twice: no defence-changing result |
| 5 | **One frontier model** in the generation set; plan at least a fifth of the $500 | 1, 3 | Sprint 2 reviewer ask; unused money |
| 6 | **Pre-freeze red-team, Thu 10 Dec** (dated) | 5 | New learning 1 |
| 7 | One transcript box, one hero figure, an objections section; **8 pages max** | 7 | Sprint 2 ran 10 + 15 |
| 8 | Keep the sprint-2 discipline: n near 100, numeric predictions with verdicts, margins, Holm, tagged freeze, deviations log, own bugs disclosed | 5, 7 | It worked |

**Prep dates:** standby until Sun 6 Dec; steps 1-6 from 6 to 10 Dec; red-team and freeze Thu 10 Dec night; sprint Fri 11 Dec. Deadline Mon 14 Dec 17:29 IST.


---

# Appendix: lessons from the collusion sprint (copy of God\Learnings\Research\AI_Collusion_Sprint_2026\Learning.md)


My entry: **Cartels Under Model Replacement: Does a Language-Model Cartel Survive a Firm Swap?** (solo, first sprint).
Official result: **top 10% of 390+** (Apart email, 17 Nov 2026). No numeric scores were released.
Sources: six comparison files in `God\Learnings\Research\AI_Collusion_Sprint_2026\sources\`. Files 01 to 05 compare me with each top-5 report and its reviews. File 06 compares the reviews of all six projects.

---

## 1. The top 5 at a glance

| Rank | Project | What it is | Scale and compute | Team |
|---|---|---|---|---|
| 1 | Monoculture Looks Like Collusion | A **replay test**. Re-ask each agent on the same input with the suspect channel removed. It comes with exact false-alarm guarantees (theorems). Standard audits accuse 69.3% of honest same-model games; the replay test accuses 4.2%. | About 500k calls, $44, 40 to 150 games per cell | Solo (idea predates the sprint) |
| 2 | Looking for a Hidden Agenda | An activation probe for steganography. A ladder of controls shows the probe read the **prompt** (AUROC 1.000, then 0.000 when prompts are swapped). Once fixed, it is no better than reading the text. | About 1,500 summaries, under $1, Qwen3-8B | Solo |
| 3 | Do collusion probes generalise? | An **audit of a published detector** (NARCBench). It found a bug anyone can verify in the released code (empty scored turns) and showed the probe reacts to harmless prompt edits. | 124 per edit, H100s, Qwen3-14B/32B | Solo |
| 4 | Signal or Coincidence? | A **canary audit**. A random private target makes chance exactly known. It traces which field carried the signal, and an adaptive attacker beats sanitisers. | 33 arms x 100-150 seeds, $4.35 total | Solo |
| 5 | Dolos-1.5B stego exfiltration | **Detect, decode, suppress.** A counterfactual audit, a decoder that recovers 93% of characters (chance is 6%), and a subspace fix that cuts recovery from 91% to 7%. | 8 pairs per test, 1.5B open model | Solo |

All five winners were solo, and most were cheap. Being alone and having one GPU was not what held me back.

## 2. What was different about mine

**The genre.** Four of the five winners asked a measurement question: *is this evidence of collusion actually evidence?* Each one built or broke a detector. I asked an intervention question: *what happens if you swap a firm?* My headline answer was a null ("the cartel survives"). The judges ranked "test whether a tool works, and ship a better one" above "test what happens if".

**The confound.** Every winner was praised for a control that rules out a lookalike explanation: a shared model that looks like collusion, a prompt that looks like intent, a coincidence that looks like coordination. My sharpest review found a lookalike inside my own metric. The collusion index averages all firms, including the newcomer, so a newcomer pricing at the floor would cut it by about a third on its own. **The judges rewarded the winners for finding a confound and flagged me for containing one.** My follow-up showed the incumbents fell almost as much and lost about 30% of profit, so the result holds. But the reviewer had to ask; the paper never tested it.

**Sample size and statistics.** The winners had 40 to 150 runs per cell, formal tests, correction for multiple comparisons, and power tables (ranks 1 and 4). I had n = 5 to 20 in Table 1 and 4 to 5 in most ablations. I used bootstrap intervals only, and I called nulls "essentially unchanged" without an equivalence margin. Rank 4 bought 100+ seeds for $4 by making each sample a single call. My unit was a 60-round, three-firm game, which is expensive by design.

**A reusable tool.** Ranks 1, 3, 4 and 5 each left something others can run or adopt: an algorithm, a checklist or a decoder. Mine left a harness tied to one game.

**Presentation.** Three winners were praised for their writing by name; nobody mentioned mine. Winners told one story, with one figure carrying the paper and a real transcript box. Mine had twelve ablations plus human games and read like a lab notebook.

**Where mine was better.** The judges noticed these, and they are worth keeping:
- **Emergent collusion.** My cartels formed without being told to. Every winner's colluders were instructed, and rank 4's main criticism was exactly that.
- **A plan frozen before any data**, with a deviations log. This was stronger than ranks 2, 3 and 5, which had none.
- **A positive control with a dose** (one and two undercutters), which makes the null credible.
- **Four model families.** Ranks 2, 3 and 5 used one family each.
- **A list of assumptions**, each with what changes if it fails, plus a "not run" table.
- **An interaction result** that reviewers called the most important finding: cut the messages and swap in a fresh copy, and the price drops by 0.22 to 0.33, while either change alone did nothing.
- **The question came straight from the sprint brief** (Q1.2), and no one had studied it before.

## 3. Learnings

1. **Attack your own metric before the judges do.** For every headline number, ask: what does a trivial agent score? Does the treatment move the number mechanically? Who contributes to the average? Put that baseline row in the main table. *This single table was the gap between my review and a winner's review.*
2. **Make the lookalike-killing control the headline.** Name the boring explanation (shared model, prompt, chance, the newcomer's own seat) and build the one arm that rules it out: a swap, a replay, a canary or a permutation.
3. **Prefer questions whose answer changes a decision about a tool or a published claim.** Auditing a detector or a released benchmark is cheap and carries a lot of weight. "Swaps don't break cartels" changes little; "this collusion screen is wrong X% of the time" changes what people use.
4. **Ship an instrument, not only a finding.** End with an algorithm box, a cost per audit, or a checklist others can apply.
5. **Choose a cheap unit so n reaches about 100 per arm.** Count the calls per sample before the sprint. If a cell can't reach 30 or more, redesign the unit (shorter games, single-call episodes, replays from a checkpoint).
6. **Give nulls a number.** Set a smallest effect of interest in advance, run equivalence tests, and add a power line. "No effect" then becomes a measured claim.
7. **Pre-register hypotheses with numeric predictions and give each a verdict, misses included.** Rank 1 reported its own failed prediction and still won. Keep my habit of freezing the plan and logging deviations; it was already better than most winners'.
8. **Chase the interesting interaction to its mechanism.** When one result is surprising (messages x swap), spend the last day on *why* (message content, how the newcomer is recruited), not on ablations 9 to 12.
9. **One story, one figure, one transcript, about 7 pages.** Move the rest of the catalogue to the repo. Add an objections section that answers the three likeliest criticisms with numbers.
10. **Name the coordination type** (instructed or emergent, explicit or tacit) and include the opposite arm.
11. **Compute decides the design, not the other way round.** The winners spent $0 to $44. Plan the cheap unit first, then the question that fits it.

## 4. Starting over: same sprint, same one GPU and $50, knowing all this

### Target rank 3: keep my question, fix execution and presentation

This is realistic with the work I already had. The judges already liked the question, the preregistration and the interaction.

- **Before Friday (prep):** read the top detection papers in the brief. Write the plan with the outcome split by firm, and freeze it. Pre-test that gemma forms cartels locally and time one game.
- **Primary preregistered question:** a 2x2 design, **messages (on/off) x swap (none/fresh copy)**, branched from the same checkpoint, with the **interaction** as the main hypothesis and a numeric prediction.
- **Outcomes fixed in advance, per seat:** the incumbents' index, the newcomer's index, the lowest (transaction) price, and profits. Add a **mechanical baseline row** ("newcomer fixed at the floor" and "newcomer at its old price"), so the confound is ruled out in Table 1 itself.
- **Recruitment controls:** a newcomer blind to messages while the incumbents keep talking; a same-agent restart (history kept) as a placebo; a filter that removes price numbers from messages as the *countermeasure* arm.
- **n of 30 or more per cell.** Branch late from a few checkpoints and run short post-swap windows (about 15 rounds). Use local gemma for volume. Spend the $50 only on a second-family replication of the 2x2, first.
- **Statistics:** a paired permutation test of the interaction, Holm correction over the Table 1 family, equivalence bounds (for example ±0.05) for the clone null, and one power line.
- **Paper:** a claim title ("Swapping the model doesn't break an LLM cartel; cutting its messages does"); one schematic; Figure 4 (the interaction) as the hero; one transcript box showing a newcomer being recruited; an objections section; a five-line protocol for operators; about 7 pages. Twelve ablations go to the repo.
- **Keep** the positive control, four families if the budget allows, the assumptions table, and the human games as a short box only.

### Target rank 1: same domain, change the question to a tool

The winning pattern: a quantified failure of current practice, plus a reusable audit with a guarantee, validated on controls. My unique asset is **emergent, uninstructed cartels**, which none of the winners had. So:

- **Question:** "Is a high price an *agreement* or just *parallelism*? A message-replay audit for LLM pricing agents."
- **Step 1, the failure number:** run price-based collusion screens (high price, low variance, price matching) on honest markets: same-model firms with no messages, and firms told to compete. Report how often the screen calls them cartels. That number opens the paper.
- **Step 2, the instrument:** for each round, re-ask each firm's pricing call with the message channel removed (or with other firms' messages swapped for ones from another run). If the price depends on messages beyond what the replays show, that is evidence of agreement. Each replay is a single cheap call, so a local GPU reaches thousands. Fix the false-alarm rate on the honest markets and state the assumptions.
- **Step 3, validation:**
  - Positive controls: instructed cartels, and my emergent gemma cartels.
  - Negative controls: same-model firms with no messages, and a public-information "vendor".
  - Adaptive attacker: firms told to hide the deal in innocent-looking messages.
  - Report detection at a fixed 5% false-alarm rate.
- **Step 4, use it:** apply the audit to my swap result. Does the cartel price still depend on messages after a fresh copy arrives? That folds my original question in as the demo.
- **Deliverables:** an algorithm box, a cost per audit, a checklist, a claim title, one figure.
- **Honest caveat:** rank 1 had an idea that predated the sprint and theorems. Rank 1 is not guaranteed. This plan lands in the top-5 genre, and its edge over ranks 1 and 4 is emergent collusion.

### Day plan (both versions)

| When | Do |
|---|---|
| Week before | Read the brief's detection papers; pick the cheap unit; time it locally; get compute credits on day 0, not mid-sprint |
| Fri evening | Freeze the plan: hypotheses with numbers, per-seat outcomes, mechanical baseline, equivalence margin. Tag it |
| Fri night to Sat | Run the primary cells to n of 30 or more first; check the baseline row the moment data lands |
| Sat evening | Rerun one surprising result on fresh seeds with a written prediction; stop adding arms |
| Sun | Write: one story, hero figure, transcript box, objections section, checklist. Have someone (or an adversarial reviewer prompt) attack the metric |
| Before submit | Map every number to its source; rebuild from a clean clone; put the long abstract in the form |

## 5. One line to remember

**The winners proved their evidence was real; I proved my result survived, and left a judge to find the confound in my own number. Next time, split the number first and build the tool that tests it.**
