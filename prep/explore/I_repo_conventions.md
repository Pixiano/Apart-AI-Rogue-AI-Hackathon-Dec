# I: repository conventions from the earlier Apart sprint repos (7 Dec 2026)

Sources, read only: `Pixiano/Apart-AI-Collusion-Sprint-Oct` (sprint 1, "Collusion") and `Pixiano/Apart-AI-Swarm-Alignment-Hackathon-Nov` (sprint 2, "Swarm"), via `gh` and the local clones. The Swarm local clone is behind GitHub (only `README.md` and `.gitignore` tracked), so Swarm files were read from GitHub. Nothing was changed on either repo.

New repo: `Pixiano/Apart-AI-Rogue-AI-Hackathon-Dec` (private, SHA-256 objects, default branch `main`).

## 1. GitHub settings

| Convention | Collusion | Swarm | New repo now | Do now / later |
|---|---|---|---|---|
| Name | `Apart-AI-Collusion-Sprint-Oct` | `Apart-AI-Swarm-Alignment-Hackathon-Nov` | `Apart-AI-Rogue-AI-Hackathon-Dec` | Already matches (`Apart-AI-<Sprint>-<Mon>`) |
| Visibility | Public | Public | Private | **Keep private** until judging ends (infohazard rule); make public later only if Apart allows |
| Description | "Apart AI Collusion Sprint (Oct 2026): does LLM agent collusion survive mid-episode agent replacement?" | "Pre-registered study: does what scripted peers say change whether LLM agents read and write an unannounced shared file? Swarm Alignment Hackathon (Apart Research), Nov 2026." | Empty | **Now** (Swarm style, see section 5) |
| Homepage | empty | Apart project page | empty | **Later**: Apart project page URL after submission |
| Topics | ai-safety, apart-research, collusion, llm-agents, multi-agent, research-sprint | ai-safety, llm-agents, multi-agent, pre-registration, reproducible-research, swarm-alignment | none | **Now** (section 5) |
| Licence (detected) | MIT | MIT | none | Detected automatically once `LICENSE` is pushed |
| Issues | on | on | on | Keep |
| Wiki | on | off | off | Keep off (latest repo has it off) |
| Discussions | off | off | off | Keep |
| Projects | on | on | on | Keep (default) |
| Default branch | main | main | main | Keep |
| Merge options, auto-merge, delete-branch | defaults (all merge types on, auto-merge off, delete-branch off) | same | defaults | Keep |
| Pages | off | off | off | Keep |
| Secret scanning + push protection | on | off | off | **Now** (Collusion had them; cheap insurance). On a private repo this may need GitHub Advanced Security; if the command is refused, turn it on when the repo goes public |

## 2. Tags and releases

| Convention | Collusion | Swarm | New repo plan |
|---|---|---|---|
| Plan freeze tag | `prereg-v1` "Pre-registration v1.0, frozen before any experiment code or data" (22 Oct, day before start) | `plan-freeze` "Plan frozen before sprint start" + `prereg-v1` after start, before any run | `prereg-v1` at the freeze, **Thu 10 Dec** (after the red-team). If the plan is refined after the sprint start but before the first run, add `prereg-v1.1` with the reason |
| Pre-sprint marker | `pre-sprint` "Last state before the sprint starts (2026-10-23): planning, docs and tooling only, no experiment code or results" | none | `pre-sprint`, **Fri 11 Dec before 17:30 IST** |
| Sprint start | `sprint-start` "Sprint begun (2026-10-23): author's go; harness work starts here" (same commit as `pre-sprint`) | none | Optional; skip unless a separate marker is wanted (same commit as `pre-sprint` anyway) |
| Hash freezes | none | `prereg-v1.1a` (prompt and pool hashes before first pilot), `prereg-v1.1b` (analysis script, roster, settings before first confirmatory call) | **During sprint**: `prereg-v1.1a` before the first pilot replay, `prereg-v1.1b` before the first confirmatory run, if prompts and analysis are hashed |
| Submission tag | `submitted` (lightweight) | `submitted` (annotated) "Submitted to the Apart Research Swarm Alignment Hackathon, 9 November 2026" | `submitted`, annotated, **Mon 14 Dec** at submission |
| Tag type | annotated except `submitted` | all annotated | **All annotated**, one-line message: what is frozen and when |
| Release | none | One release on `submitted`: "Submission: Swarm Alignment Hackathon (Apart Research), 9 November 2026", assets report.pdf, slides.pdf, supplement.pdf; note that raw logs are not included and can be requested via an issue | Same, **Mon 14 Dec** after submitting (private repo is fine; visible when public) |
| History rewrite note | README notes one rewrite (25 Oct) to remove non-public material; tags re-created | none | Avoid: check every commit for local paths, provider/tool names and private notes **before** the first push of sprint work |

## 3. Files

| File | Collusion | Swarm | New repo now | Later |
|---|---|---|---|---|
| `README.md` | Yes | Yes | **Rewritten now** (section 4) | Results, figures, quickstart after runs |
| `LICENSE` (MIT) | "Copyright (c) 2026 Vatsal" | "Copyright (c) 2026 Vatsal Kumar" | **Added** (MIT, Vatsal Kumar) | Data licence (Collusion: CC BY 4.0 for `data/`) if data is released |
| `CITATION.cff` | Placeholder (title "placeholder title") | Full: title, type software, author Kumar Vatsal, version v1, date-released, repo, licence, abstract, keywords | **Added** as placeholder (working title, no version/date/abstract) | Final title, `version: "v1"`, `date-released`, abstract at submission |
| `.gitignore` | Deny-list (secrets, python, models, os/editor, `_local/`, papers) | Allow-list (`*` then `!path`) | **Extended** deny-list: kept all six existing lines, added `.env.*`, `*.key`, `.venv/`, `venv/`, `*.gguf`, `*.safetensors`, `papers/txt/`, `.DS_Store`, `Thumbs.db`, `.vscode/`, `.idea/` | Add data/video lines when those exist (e.g. `data/dev/`, `*.wav`, `*.mp4`) |
| `.gitattributes` | none | `* text=auto eol=lf`, `*.svg text eol=lf`, `*.pdf binary` (so prereg hashes check on Windows) | **Added** (same, plus `*.png binary`) | none. Note: 3 files are checked out as CRLF today; `git add --renormalize .` is a no-op on content (index is already LF) |
| `.github/workflows/` | `tests.yml` (pip install, run tests, no network) | `ci.yml` (stdlib tests + prompt-hash check against frozen manifest) | Not added: no code or tests yet | **During sprint**, once `tests/` exists: copy Swarm `ci.yml` pattern (stdlib tests + hash check) |
| `.github/ISSUE_TEMPLATE/data_request.md` | none | "Request raw episode logs" | Not added: no data yet | **After submission**, if raw traces are withheld |
| `TROUBLESHOOTING.md`, `FOLLOW_UP.md` | none | Yes | No | After the sprint (FOLLOW_UP after reviews) |
| `requirements.txt` | Yes | Yes | No | When code exists |
| `references.bib`, `papers/README.md` | Yes (at `pre-sprint` tag) | `papers/README.md` | No (`papers/` left untouched as instructed; list is in `prep/explore/E_paper_list.md`) | Before submission: `papers/README.md` listing papers, PDFs untracked |
| `general/README.md` | Layout, conventions, README-history snapshots via a local pre-commit hook | Same idea (local) | **Added** as `Documentation/general/README.md` (Documentation folder kept as chosen) | README-history hook: optional, skip |
| Daily log `YYYY/YYYY-MM/YYYY-MM-DD/00_SUMMARY.md` + `01_DISCLOSURE_LOG.md` | At repo root `2026/` | local only | Already present under `Documentation/2026/` | Keep adding a folder per day |
| `prereg/` (`PREREG_v1.md`, `DEVIATIONS.md`, hash manifests) | `03_PREREG.md` in daily folder | `prereg/` folder | No | **Thu 10 Dec**: `prereg/PREREG_v1.md` + empty `prereg/DEVIATIONS.md`, then tag |
| `docs/` (report.pdf, supplement.pdf, slides.pdf, figures/, data/, examples/, INDEX.md) | `Submission/`, `assets/` | `docs/` | No | After the sprint |
| Badges | Banner image, tests, status, code MIT, data CC BY, python, models, runs | tests, licence | **Added** static: status pre-sprint, private until judging, code MIT | tests badge when CI exists; models, runs, python after the sprint |
| Commit messages | Plain sentence, no prefix | Same | Already plain | Keep; no co-author or tool attribution lines |

## 4. README sections

| Section | Collusion (`pre-sprint` / final) | Swarm (`plan-freeze` / final) | New README |
|---|---|---|---|
| Badges / banner | final only | final | Static badges now |
| Title = research question | yes | final yes (plan-freeze: event name) | Working title |
| Entry line with sprint link, dates, solo | yes | yes | Yes, plus author |
| Status line | "pre-sprint planning only. No experiment code, runs, or results exist yet." | "Status: Preparing. Nothing to run yet." | Yes, same wording |
| About the event (start, end in AoE and IST, theme, tracks, output) | no | plan-freeze yes | Yes |
| Research question / planned design / fallback | yes | final: Summary | Yes, marked not frozen |
| Repository layout table | yes | yes | Yes, kept accurate |
| Pre-registration / verify tags | final | final, with tag table and verify steps | Tag table now (planned, none exist yet); verify steps later |
| Prior work and disclosure (link to disclosure log) | yes | final: "Prior work" | Yes |
| Note on deviations | no | plan-freeze yes | Yes |
| Infohazard / privacy | no | no | **New, required by this sprint** |
| Ethics and dual-use | yes | Limitations in final | Yes |
| Results, figures, examples, quickstart, limitations, troubleshooting, video | final | final | **Later** (after runs; no results claimed now) |
| Credits and references | yes | papers/ index | Later with `papers/README.md` |
| Citing | final | final | Yes (points to placeholder CITATION.cff) |
| Contact (email) | no | yes | Yes |
| Licence | yes | yes | Yes |

## 5. Exact `gh` commands (not run; run when ready)

Proposed description (Swarm style):
"Pre-registered study: who steered an AI agent's action, its operator, injected content, or the agent itself? Placebo-controlled counterfactual replay. Rogue AI: Early Warning & Attribution Hackathon (Apart Research), Dec 2026."

Proposed topics: ai-safety, apart-research, llm-agents, agent-attribution, pre-registration, reproducible-research, research-sprint, counterfactual-replay

```bash
R=Pixiano/Apart-AI-Rogue-AI-Hackathon-Dec

# now: description, topics, wiki off (issues on, discussions off, projects on are already set)
gh repo edit $R \
  --description "Pre-registered study: who steered an AI agent's action, its operator, injected content, or the agent itself? Placebo-controlled counterfactual replay. Rogue AI: Early Warning & Attribution Hackathon (Apart Research), Dec 2026." \
  --add-topic ai-safety,apart-research,llm-agents,agent-attribution,pre-registration,reproducible-research,research-sprint,counterfactual-replay \
  --enable-wiki=false --enable-issues=true --enable-discussions=false

# now (may be refused on a private repo without Advanced Security; then do it when public)
gh api -X PATCH repos/$R -f 'security_and_analysis[secret_scanning][status]=enabled' \
  -f 'security_and_analysis[secret_scanning_push_protection][status]=enabled'

# check
gh repo view $R --json description,repositoryTopics,visibility,licenseInfo,hasWikiEnabled,hasIssuesEnabled
```

## 6. Tag and release plan

| When (IST) | Command | Message |
|---|---|---|
| Thu 10 Dec, after red-team, before any experimental run | `git tag -a prereg-v1 -m "Pre-registration v1, frozen before any experiment code, run or data (plan freeze, 10 Dec 2026)"` then `git push origin prereg-v1` | as shown |
| Fri 11 Dec, before 17:30 | `git tag -a pre-sprint -m "Last state before the sprint starts (2026-12-11 17:30 IST): planning, docs and setup only, no experiment code or results"` then `git push origin pre-sprint` | as shown |
| Sprint, before first pilot replay (if prompts are hashed) | `git tag -a prereg-v1.1a -m "Hashes of prompts, placebo pool and replay inputs; frozen before the first pilot replay"` | as shown |
| Sprint, before first confirmatory run | `git tag -a prereg-v1.1b -m "Analysis script hash, model roster, settings and gate results; frozen before the first confirmatory run"` | as shown |
| Mon 14 Dec, at submission (deadline 17:29) | `git tag -a submitted -m "Submitted to the Apart Research Rogue AI: Early Warning & Attribution Hackathon, 14 December 2026"` then `git push origin submitted` | as shown |
| Mon 14 Dec, after submission | `gh release create submitted -R Pixiano/Apart-AI-Rogue-AI-Hackathon-Dec --title "Submission: Rogue AI: Early Warning & Attribution Hackathon (Apart Research), 14 December 2026" --notes "Submitted version of the study '<final title>'. Attached: the report, the supplement and the slide deck. Raw traces are not included; open an issue to request them." docs/report.pdf docs/supplement.pdf docs/slides.pdf` | Swarm wording |
| After submission | `gh repo edit Pixiano/Apart-AI-Rogue-AI-Hackathon-Dec --homepage "<Apart project page URL>"`; update `CITATION.cff` (title, version v1, date-released, abstract) | |
| After judging, only if Apart allows publication | `gh repo edit Pixiano/Apart-AI-Rogue-AI-Hackathon-Dec --visibility public --accept-visibility-change-consequences`, then turn on secret scanning if it was refused | Re-check for infohazard content first |
