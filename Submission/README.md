# Submission: report template (imported from Sprint 2, 7 Dec 2026)

Structure only, no content. Build: `python -I -B Submission/build.py` → `report/build/report.pdf` (main text + Appendix A + LLM usage) and `supplement.pdf` (other appendices). Needs Chrome at the default path.

- `report/sections/*.html`: main text, sorted by file name. `report/appendix/*.html`: A and Z go into the main PDF, B-J into the supplement.
- Cite as `{Key2026}`; keys come from `refs/REFS.md` (`N. **[Key]** text` per line). Numbering is by first citation. Unknown keys fail the build.
- Figures: `figures/svg/*.svg`, referenced as `src="fig/name.svg"`.
- Delete every `<!-- GUIDE -->` comment before submitting.

## Rules (from the sprint page and Apart template; re-check the Guidelines tab)
- PDF, **at most 8 pages** excluding references and appendices; abstract **150-250 words**; title, authors, affiliation, "With Apart Research".
- **Required:** appendix "Limitations and Dual-Use / Ethical Considerations"; a section on **how a more capable agent could defeat the approach**; LLM usage statement.
- Also submit: one-page card, canary-tagged dataset. Repo private until the infohazard review.
- Template sections: Introduction, Related Work, Methods, Results, Discussion and Limitations, Conclusion, Code and Data, Author Contributions, References, Appendix. Rough split: Intro + Related 1 p, Methods + Results 2.5-5 p, Discussion 0.5-1 p.
- Apart template asks: "what did NOT work" in Methods; robustness and significance in Results; assumptions and how interpretation changes if one fails, in Limitations; at least one figure with a self-contained caption.
