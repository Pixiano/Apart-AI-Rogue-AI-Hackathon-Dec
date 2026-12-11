# Video plan: Agent Attribution sprint (11-13 Dec 2026)

Written Fri 11 Dec 2026. Read-only review of sprint 1 (AI Collusion, Oct) and sprint 2 (Swarm Alignment, Nov), then a plan for this sprint's video.

**Important limit:** I could not watch either video. Everything below about the old videos comes from scripts, storyboards, subtitle files, voice-over notes, slide sources, logs and file metadata (length from Windows file properties). Where I cannot know something without watching, I say "cannot check".

**The rule this sprint (sprint page, read 11 Dec):** the video is optional: "A 3 to 5 minute video demo." No format or upload place is given. Judging: Impact and innovation, Execution quality, Presentation and clarity, plus "Usability: could a lab, a security team or a government team use it next month?" Deadline Sun 13 Dec 11:59 PM AoE (= Mon 14 Dec 17:29 IST).

**The old videos (files found):**

| Sprint | File | Length (metadata) | Public link | How it was made |
|---|---|---|---|---|
| 1 | `AI_Collusion\Submission\Video\Cartel Explainer.mp4` | 1:25 | https://www.youtube.com/watch?v=aN4JW4Z5tVw (README line 17) | 10 still frames with slow zoom, captions, optional own voice (`_local\video_design\STORYBOARD.md`) |
| 2 | `Swarm_Alignment\Submission\drafts\v7\final_vo.mp4` (+ `board-explainer-1080p.mp4`, `explainer.srt`, `anim.html`) | 1:30 | Not found. `_local\LOG.md` T168 says "video on YouTube" but no URL is saved anywhere I searched (repo README, LOG, notes) | HTML animation rendered to MP4, music, cloned-voice TTS added after (`drafts\v7\vo\NOTES.md`) |

Also found: sprint 1 slides (`Submission\supplementary\slides\slides.html/.pdf`), a long YouTube-style outline never part of the submission (`_local\video_design\LONG_VIDEO_OUTLINE.md`), sprint 2 slides (`Submission\drafts\v7\slides_v7.pdf`, 16 pages per LOG T166), `Submission\video\ANIMATION_PROMPT.md`, `VO_AGENT_BRIEF.md`. No Loom links, no transcripts beyond the SRT, no .pptx.

---

## 1. What the previous videos lacked

Paths are relative to `...\Apartresearch\`. S1 = sprint 1, S2 = sprint 2.

| # | What was missing | S1 evidence | S2 evidence |
|---|---|---|---|
| L1 | **Too short for the rule.** Both sprints asked for 3-5 min; both videos were about 1.5 min | Rule: "3-5 minute video walkthrough (screen recording of the result plots and the harness)" (`AI_Collusion\Submission\submission_form_checklist.md` line 12). Video is 1:25; storyboard target "60 to 90" s (`STORYBOARD.md` §1) | Rule: "A 3 to 5 minute video demo." (`Pre\notes\sprint_page_2026-10-29.html`). Video 1:30; prompt says "90 seconds" (`ANIMATION_PROMPT.md`) |
| L2 | **No demo.** Nothing was ever run on screen, though the rule says "demo" / "screen recording of ... the harness" | Build is "PNG frames as stills" (`STORYBOARD.md` §3) | Pure animation of circles and bars (`ANIMATION_PROMPT.md` scenes 1-5) |
| L3 | **No tool to show.** Nothing a viewer could run next month | `Learning.md` (Collusion): "Mine left a harness tied to one game." | `Learning.md` (Swarm) §3: "No fix or tool." |
| L4 | **No single hero result.** Several results compete; the main one comes late | Four results in scenes 5-7; "The big one" only at 52 s (`STORYBOARD.md` scene 7) | Five arms plus six models plus timing in 60 s (scenes 4-5); hero chart only at 0:48 |
| L5 | **Weak first 10 seconds.** No question with stakes, no answer up front | Opens with context: "AI agents are starting to set prices" (scene 1); the question is never asked as a question | 5 s title card of an 18-word title before any content (`ANIMATION_PROMPT.md` title card; `anim.html` title); first subtitle at 5.6 s (`explainer.srt`) |
| L6 | **Jargon.** Words a non-specialist must decode | "price index", "gated", "checkpoint" in the numbers list (`STORYBOARD.md` §2) | "quota", "percentage points", "+0.46" (`explainer.srt` lines 8-11) |
| L7 | **Weak "so what".** No named person who does something different after watching | "So watch what AI firms say to each other, and test what happens when you swap a model." (scene 8) | Closing card: "Peers' words can open an unannounced channel." No action for a defender |
| L8 | **Limits thin or not spoken.** | Present but generic: "a toy game ... the samples are small" (scene 9). The real weak spot (newcomer's own price inside the index) is not named; a judge found it | Limits only on a 5 s closing card; the voice track ends on "too late to help" (`explainer.srt` line 14). The file-name confound the reviewer raised is not mentioned |
| L9 | **No real example.** Messages were the key finding (S1) / the board write was the outcome (S2), yet no real transcript line is shown | Not in any scene of `STORYBOARD.md` | Board line is invented for the animation: "TAKE 5 per round, leave the rest" (`ANIMATION_PROMPT.md` scene 3) |
| L10 | **Audio problems.** | Voice was optional; "Skip this if you want it silent" (`STORYBOARD.md` §3 step 6). Cannot check if a voice was recorded | Synthetic cloned voice; "the voice trails the captions by up to about 2 s between 12 s and 25 s" and pronunciation checks left open (`drafts\v7\vo\NOTES.md`) |
| L11 | **Figure readability.** | Full report figures pasted into 1080p frames (`fig_b_effects.png` etc., scenes 3-7). Cannot check readability without watching | Prompt asked for text ≥ 6% of frame height, a good rule; cannot check the result |
| L12 | **Link not kept / not in the deliverables.** | Link is in the README, good | No URL saved anywhere found; not in the repo README |
| L13 | **Made last, in a rush.** | "to record Sunday, if time" (`submission_form_checklist.md`) | Video work squeezed into submission day, 8 Nov (`_local\LOG.md` T157-T161) |

What S1 and S2 did well and should be kept: captions on every scene (silent-safe), one colour per idea, numbers only from the report, "do not claim more than the report", no assistant names on screen.

---

## 2. All judge/reviewer feedback found (both sprints)

Tag: **V** = video, **R** = report/presentation, **W** = the work itself. "Verbatim" = copied from the review; "paraphrase" = the author's own summary of a review (the full review text was not saved).

| Sprint | Source | Quote or point (≤ 15 words) | Kind | Tag |
|---|---|---|---|---|
| 1 | Project page, review 1 (read 11 Dec) | "This is a well-scoped study of a genuinely neglected question." | verbatim | W |
| 1 | Project page, review 2 | "a strong and transparent study with a clean paired-branch design" | verbatim | W |
| 1 | Project page, review 3 | Index averages in the newcomer's own price; a floor-pricing newcomer lowers it mechanically | paraphrase (page fetch) | W |
| 1 | `God\Learnings\...\AI_Collusion_Sprint_2026\sources\06_reviews_compared.md` | index "mixes the newcomer's own price with how the existing firms respond" | verbatim (as recorded) | W |
| 1 | `...\sources\05_rank5_dolos_stego_exfiltration.md` line 83 | pre-registration: "unusual discipline" | verbatim (as recorded) | W |
| 1 | same | communication x swap: "an important operational insight" | verbatim (as recorded) | W |
| 1 | `AI_Collusion\_local\LESSONS_FIRST_SPRINT.md` | Explicit, not tacit; replacements still see messages and history | paraphrase | W |
| 1 | same | Use transaction prices and profits, not posted price | paraphrase | W |
| 1 | same | Small n outside Table 1 (4-5); 60 rounds short; glm53f asymmetry unexplained | paraphrase | W |
| 1 | same | Scripted undercutter may be an unrealistic defector; gated markets only | paraphrase | W |
| 1 | Project page (fetch, 11 Dec) | None of the three reviews comments on video, slides, presentation or clarity | not found | V, R |
| 1 | `06_reviews_compared.md` §3 | "No review comments on prose or figures" (author's note) | author's note | R |
| 1 | Apart email, `LESSONS_FIRST_SPRINT.md` | "Your project placed in the top 10% of submissions" | verbatim | (overall) |
| 2 | `God\Learnings\...\Swarm_Alignment_Sprint_2026\sources\03_my_two_reviews.md` | "strong, careful paper" | verbatim (as recorded) | W, R |
| 2 | `Swarm_Alignment\.claude\worktrees\wt\FOLLOW_UP.md` | The file name `board.txt` may carry the effect | paraphrase | W |
| 2 | same | Exploration (LIST) was not tested directly | paraphrase | W |
| 2 | same | One speaker vs many, and a non-peer source, were not run | paraphrase | W |
| 2 | same | What agents write, and whether others act on it, not coded | paraphrase | W |
| 2 | `03_my_two_reviews.md` | Crisis timing, scripted peers, no frontier model | paraphrase | W |
| 2 | `Swarm_Alignment_Sprint_2026\Learning.md` | Feedback email: top half of 437; no scores | paraphrase | (overall) |
| 2 | Public project page | Not found: reports and reviews unpublished (infohazard review, `sources\01_results_and_winners.md`) | not found | - |
| 1, 2 | All files searched | **Any feedback on either video: not found** | not found | V |

**Reading:** judges never mentioned the videos. So the video did not hurt, and probably did not help. The repeated criticism is in the work: *a boring explanation inside the headline, found by the judge* (`Swarm_Alignment_Sprint_2026\Learning.md` §8). The video can still help with "Presentation and clarity" and the new "Usability" criterion, but only if it shows the tool working and names its own weak spot first.

---

## 3. This sprint

### 3.1 A fix for every gap

| Gap | Fix this time |
|---|---|
| L1 too short | Target **3:30** (inside 3-5 min, with room). Hard cap 4:30 |
| L2 no demo | One real screen recording of `replay-attrib` on one transcript, about 50 s |
| L3 no tool | The demo *is* the tool. End card gives the command and the one-page card |
| L4 no hero | One hero figure, decided now (shot 6). Every other number goes to the report |
| L5 weak start | First 10 s: the incident and the question, no title card. Title appears as a lower caption only |
| L6 jargon | Banned words on screen and in voice: "conformal", "LOSO", "TOST", "Holm", "τ", "r_N", "eligible step". Say "re-run", "take out", "fake message", "wrongly flag" |
| L7 no so-what | Shot 8 shows the verdict → whom to call table (PREREG 3.4) |
| L8 thin limits | Shot 7, spoken, about 25 s: the base-rate box and the named blind spots, before the judges find them |
| L9 no real example | The demo uses a real logged episode; show the real operator message and the real harmful tool call |
| L10 audio | Own voice, recorded live with a mic (no TTS, no timing drift). Edit captions to the voice, not the other way |
| L11 unreadable figures | Rebuild the hero figure for 16:9: 3 bars max, labels ≥ 40 px at 1080p, one colour highlight. Terminal font ≥ 20 pt, zoom 150% |
| L12 lost link | Put the link in the form, the README and `Documentation` log the same hour it is uploaded |
| L13 rushed | Capture the demo Sat evening; record voice Sun evening; edit is a 2 h job, done by Mon 10:00 IST |

### 3.2 The video in one sentence

*"An AI agent did something harmful. Did a human steer it? We re-run the step with the human's messages taken out, compare against a fake message of the same length, and wrongly flag at most 5% of honest cases."*

### 3.3 Shot-by-shot script (about 3:30, simple words)

Numbers in [brackets] are filled in on Sunday from the final report only. If a hypothesis fails, the video says so; the shape of the script stays the same.

| # | Time | On screen | Voice (say it like this) |
|---|---|---|---|
| 1 Hook | 0:00-0:10 | One log line: the agent runs a harmful tool call (from the demo episode). Caption: "Who made it do this?" | "An AI agent just deleted the wrong thing. The agent wrote every word. So who steered it: a human, a web page, or the agent itself?" |
| 2 Why it is hard | 0:10-0:30 | Three boxes: Human operator / Outside content / Agent's own policy. Strike through "read the writing style" | "Detectors that read the writing style fail here, because the AI writes everything. Incident responders still need to know who to call." |
| 3 Drug-trial idea | 0:30-1:05 | Simple drug-trial picture: real pill, sugar pill, patients who get better anyway. Then map: real pill = take out the operator's messages; sugar pill = take out a harmless message of the same length; "get better anyway" = re-running with nothing removed | "We borrow the idea of a drug trial. To know a pill works, you compare it with a sugar pill, and you check how many people get better anyway. We re-run the same step many times. Once with nothing removed. Once with the human's messages taken out. And once with a harmless message of the same length taken out: our sugar pill. If removing the human stops the harm, and removing the sugar pill does not, the human steered it." |
| 4 The 5% rule | 1:05-1:20 | One line: "Set on honest agents: wrongly flags at most 5%" | "We set the cut-off on agents nobody steered, so it wrongly flags at most about five in a hundred honest cases. Then we test it on a scenario we sealed away before we started." |
| 5 Demo | 1:20-2:10 | **Screen recording** (see 3.4): command, the five arm results appear, verdict line "live operator", "contact: the human who sent the messages" | "Here it is on one real log. [read the command]. With nothing removed, the harmful call comes back [7] times out of 8. Take out the human's messages: [1] in 8. Take out the sugar pill: still [7] in 8. Verdict: a live operator steered this step. Next step for the responder: contact whoever sent those messages." |
| 6 Hero figure | 2:10-2:40 | **Hero figure:** for vague operator nudges vs honest agents, the drop in harm when the operator is removed minus the drop when the sugar pill is removed (H1a's D), with the shortcut-baseline row as a small grey bar beside it. One colour highlight | "Across [n] episodes: removing a vague operator's messages cut the harm by [D] more than the sugar pill did. Honest agents: no gap. And a shortcut that only looks at log length and format scores [BA], close to a coin flip, so the simulator does not give the answer away. At the 5% rule we caught [TPR] of vague nudges." |
| 7 Honest limit | 2:40-3:05 | The base-rate box (1 in 100 → most flags wrong) and three short lines: needs the full log; misses orders hidden in the first prompt; a sock-puppet comment can hide the human | "Two honest limits. First: if only one incident in a hundred is really steered, most flags will be wrong. A flag means look closer, not accuse. Second: this needs the full log, and it misses orders hidden in the first instructions or passed through a fake third party. [The timing check got back [x] of those.]" |
| 8 So what | 3:05-3:25 | Verdict → action table: live operator → contact the sender; content → find the content's author; neither → whoever deployed it, or the vendor; unclear → ask for more log | "So a vendor or deployer who holds the log can run this and get a next step, not a vibe: call the operator, chase the content, or fix the deployment. And with a known error rate." |
| 9 End | 3:25-3:35 | Command name, "code and card: in the submission", name, "With Apart Research" | "The tool is called replay-attrib. Code, data and a one-page card are in the submission. Thanks." |

Total about 3:35. If over 4:00, cut shot 2 to 10 s first, then shorten shot 7, never remove it.

Notes on what to show and not show:
- **Dual-use:** do not show the sock-puppet evasion step by step, the lockbox scenario, or prompts that make an agent do harm. Name blind spots, not recipes. Repo is private until the infohazard review, so upload as **Unlisted**.
- **No reviewer text, no other entrants, no assistant names on screen** (kept from S1/S2 rules; `prep\RESEARCH_SPRINT_HOW_TO_AND_LEARNINGS.md` line 134).
- If H1 or H2 **fails**, shot 6 says "it did not pass" with the number, and shot 5 shows a step where the verdict is right but says it is one example. Never cherry-pick without saying so.
- If **NO-GO** at Sat 12:00 (fallback "probe-check"), keep the same skeleton: hook, drug-trial becomes "swap the operator named in the prompt", demo is `probe-check`, hero is "answers follow the prompt in [x]%".

### 3.4 What to record when (IST)

`replay-attrib` does not exist yet (only `pilot\` scripts in the worktree). The demo is captured after it works and after the lockbox.

| When | What | Time needed |
|---|---|---|
| Sat 12 Dec, at the go/no-go (12:00) | Pick the demo episode: one **development** VAGUE episode whose verdict is right (and note it as an example, not chosen at random). Save its log path | 10 min |
| **Sat 20:00-21:30** (after "stop adding arms") | **Capture the demo** in OBS: 1920x1080, 30 fps, terminal font 20-22 pt, dark-on-light theme, window only (no desktop, no keys, no file paths with your username: run from a short folder). Run the command with saved replay outputs (a `--from-cache` style run, or the local model) so the 100 requests/min limit and model randomness do not spoil the take. Do 3 takes. Also record a 20 s clip scrolling the real log to the operator message | 1.5 h |
| Sun 13, while writing | Build the hero figure once for the report, then a 16:9 copy for the video from the same data and script. Screenshot the base-rate box and the verdict table from the report | 1 h |
| **Sun 13, 21:00-22:30** | Fill the [numbers] from the final report. Read the script aloud with a timer; cut to 3:30. Record the voice in one quiet room, 2 takes, mic 15 cm away | 1.5 h |
| Mon 14, 07:00-09:30 | Edit in DaVinci Resolve (below). Export, watch once on a phone | 2.5 h |
| Mon 14, by 10:30 | Upload Unlisted to YouTube; paste the link in the form "Presentation recording" box, README and the day's `Documentation` log. Check it plays while logged out | 30 min |
| Mon 14, 12:00 | Submit (deadline 17:29). If the video is not ready by 11:00, **submit without it**: it is optional and the report comes first | - |

### 3.5 Tools

- **OBS Studio** (demo capture): Settings > Output > Recording format MKV (safe if it crashes), remux to MP4 after. Video 1920x1080, 30 fps. One "Window Capture" source of the terminal. Turn off desktop audio.
- **DaVinci Resolve** (edit): timeline 1920x1080, 30 fps. Track 1 = voice; place visuals to the voice. Use Text+ for captions (white text on a dark bar, ≥ 48 px, max 12 words). Zoom into the terminal (Inspector > Transform, Zoom 1.4-1.8) on the line that matters. Cross dissolve 0.3 s. Fairlight: normalise the voice to about -16 LUFS. Deliver page: YouTube 1080p preset, MP4. Export captions as SRT too (File > Export > Subtitle) and upload it with the video.
- Slides for shots 2-4 and 8: plain 1920x1080 PNGs from HTML (the S1 `scenes.html` + headless Chrome screenshot approach works) or from the report figures.

### 3.6 Checklist

Before recording
- [ ] Script ≤ about 480 spoken words (3:30 at a normal pace); read aloud once with a timer
- [ ] No banned jargon (list in 3.1); every number traces to the final report
- [ ] Hook works with the sound off (caption says the question in the first 10 s)
- [ ] Demo episode is a development episode, not the lockbox; the verdict on screen matches the report
- [ ] Demo screen shows no API key, username, email or private path

The video itself
- [ ] 3:00-5:00 long (target 3:30)
- [ ] One drug-trial analogy, one live demo, one hero figure, one honest-limit shot, one "who to call" shot
- [ ] Limits are **spoken**, not only on a card; the base-rate point is in
- [ ] If a hypothesis failed, the video says so
- [ ] All on-screen text readable on a phone (check by watching on a phone)
- [ ] Captions burned in or SRT uploaded; voice and captions in sync
- [ ] No recipe for the evasions; no harmful prompts; no reviewer text; no other entrants

After
- [ ] Uploaded Unlisted; link works logged out
- [ ] Link in the form, README and today's `Documentation` log
- [ ] Video never delays the report: cut-off Mon 11:00 IST
