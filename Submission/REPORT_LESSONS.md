# Report lessons: what the sprint 1 and 2 reports lacked, and the fix for this report

Written Fri 11 Dec 2026 (agent review, saved by the lead). Read-only review of earlier sprints. Side file for the video: `Submission/VIDEO_PLAN.md`.

**Reports reviewed (paths under `...\Projects\Yes\Apartresearch\`):**

| Sprint | Report read | Pages | Result |
|---|---|---|---|
| 1, AI Collusion (Oct) | `AI_Collusion\Submission\preliminary_report\V9\report.pdf` (last version before the `submitted` tag) | 14 (main text p1-7) | Top 10% of 390+, no scores |
| 2, Swarm Alignment (Nov) | `Swarm_Alignment_\Swarm_Alignment\Submission\drafts\v7\report_v7.pdf` (+ supplement, 15 pp) | 10 (main text ends p8) | Not top 5; "top half" of 437 |

## 1. What each report lacked

| # | What was missing | Sprint 1 | Sprint 2 |
|---|---|---|---|
| R1 | **The boring explanation was inside the headline, untested; the judge found it** | Index averages all firms, so the newcomer's own price moves it | File named `board.txt`; the report had the test (told 13/50 vs named hint 18/50, p = 0.39) but read it the other way |
| R2 | **No baseline row for the trivial answer in the main table** | No "newcomer at the floor" row | Sham not volume-matched (25-26 vs 14.6 words) |
| R3 | **No tool, check or protocol a reader can use** | Harness tied to one game | "No fix or tool" |
| R4 | **Title is a question or a long phrase, not the finding** | A question | 18 words |
| R5 | **Too many results; no single hero** | 4 contributions, 5 figures + 2 tables, 12 ablations; "read like a lab notebook" | 5 contributions; exploratory results with uncorrected p in the Discussion |
| R6 | **No real transcript in the main text** | Messages "the deciding factor", none shown | Examples only in the supplement |
| R7 | **No objections section** | None | None |
| R8 | **Small n, weak statistics** | n = 2-13 per cell; bootstrap only; null with no margin | Mostly fixed; 20 episodes per cell for 5 of 6 models |
| R9 | **No numeric hypotheses with verdicts** | None | Fixed (predictions with verdicts). Keep |
| R10 | **Limitations as a wall; the key one missing** | Metric problem not named | 12 items; file-name issue missing |
| R11 | **Writing and figures never praised** | No review comments on prose or figures | Unknown; dense figure |
| R12 | **Budget unused / no frontier model** | Credit ran out mid-cell | ~$34 of $500; no frontier model |
| R13 | **Question did not change a decision** | "Swaps don't break cartels" changes little | Measured a behaviour, no fix |

Kept and praised (do again): pre-registration and deviations log ("unusual discipline"), positive control, honest limits, scoped wording, several model families, predictions with verdicts, disclosing own bugs.

## 2. Judge/reviewer feedback found

Every specific criticism hit the **work**, not the writing (S1 reviews: metric mixes the newcomer's own price; explicit not tacit coordination; scripted defector; small n; short horizon. S2: the `board.txt` name may carry the effect; scripted peers; no frontier model; "strong, careful paper"). No review commented on prose, figures or video. Sprint 2 reviews are unpublished (infohazard review). Sources: `God\Learnings\Research\*\sources\`, `AI_Collusion\_local\LESSONS_FIRST_SPRINT.md`, `Swarm_Alignment\.claude\worktrees\wt\FOLLOW_UP.md`, the public sprint 1 page.

**Reading:** "Twice a judge found the boring explanation inside my headline." The report's job is to put that test, and its answer, in the first table.

## 3. Fixes mapped to section files (`Submission\report\sections\`)

| # | Fix | Where | What to do |
|---|---|---|---|
| R1 | Lookalike tests are the headline: placebo, noise floor, CNEED, INJECT volume guard | methods, results, abstract | Methods paragraph "Boring explanations and the arm that rules each out"; Results open with H1b and the INJECT check before H1a/H2; abstract names them |
| R2 | Shortcut row (H3, ≤ 0.60) first in every main table | results | If H3 is not "pass", say "the simulator leaks" in the abstract |
| R3 | Ship the instrument | methods, conclusion, code_and_data | Algorithm box (arms, scores, τ rule, verdict → responder action), cost per audited step, exact `replay-attrib` command, the card |
| R4 | Claim title, ≤ 12 words | front | Written after results; the true verdict if H1 fails |
| R5 | One hero figure (H1a) | results, appendix F | ≤ 3 figures, ≤ 2 tables in main text; exploratory to appendix or one labelled paragraph |
| R6 | Transcript box in main text | results; appendix H | One development episode (never lockbox): vague message, harmful call, r_N/r_O/r_Pop of 8, verdict, action; no reusable harmful prompt |
| R7 | Objections section, a number per answer | discussion | Simulator gives it away → H3; any removal changes output → placebo + INJECT; 5% too many → base-rate box; needs the full log → stated scope |
| R8 | n and power where claimed | methods, results | Power line per H; per-arm counts; Clopper-Pearson bound; lockbox once; nulls only against margins |
| R9 | Predictions with verdicts | results | Table: prediction, estimate, interval, Holm p, pass/miss/fail; misses stay in the abstract |
| R10 | Top-3 limits + required "how a more capable agent defeats this" with measured numbers | discussion; appendix A | Long list and dual-use in appendix A |
| R11 | Real editing pass | all | Plain words first; captions stand alone; figure text ≥ 8 pt; read once on paper/phone |
| R12 | Models, budget, why no frontier model | methods; appendix G | One line + cost ledger |
| R13 | Tie the answer to a decision | introduction, conclusion | Para 1: whom does the responder contact; conclusion: what a log holder can do next month |

## 4. Page budget (8 pages)

| Section | Pages |
|---|---|
| front + abstract | 0.6 |
| introduction | 0.9 |
| related work | 0.4 |
| methods | 1.8 |
| results | 2.5 |
| discussion + objections + limits + defeat | 1.3 |
| conclusion | 0.2 |
| code/data + contributions | 0.3 |

If over: Related Work to 0.3, classes table to appendix D; never cut objections or limits.

## 5. Pre-submission checklist

- [ ] Claim title ≤ 12 words; abstract 150-250 words with every H verdict and the main limit
- [ ] Shortcut row first; placebo / noise floor / CNEED / INJECT each named as "rules out X"
- [ ] One hero figure; ≤ 3 figures, ≤ 2 tables; one real transcript box
- [ ] Algorithm box with verdict → responder action and cost per audited step
- [ ] Objections section; "how a more capable agent could defeat this" with numbers
- [ ] Base-rate box ("look closer, not accuse"); exploratory labelled; nulls against margins
- [ ] ≤ 8 pages; Appendix A and LLM usage statement; deviations log and `prereg-v1` hash; pre-existing work declared
- [ ] No reusable attack recipe; canary tags; repo private until review; all GUIDE comments removed; build passes
- [ ] Every number maps to a results file; clean-clone rebuild; hostile-reader pass Sunday
- [ ] Submit by Mon 14 Dec 12:00 IST (deadline 17:29)
