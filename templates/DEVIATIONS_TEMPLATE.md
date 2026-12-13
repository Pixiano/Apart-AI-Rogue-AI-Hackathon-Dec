# Deviations and additions after `<prereg-vN>`

One row per change, appended in time order and never edited afterwards (correct with a new row). IDs: **D-001...** for deviations from the frozen plan, **A-001...** for exploratory additions. Additions never change the frozen confirmatory tests.

**When** = date and time with time zone, plus what had been seen: "before any data", "after the pilot, no confirmatory data seen", "after confirmatory results were seen" (then every number it touches is post hoc).
**Type** = Infra (no design change) / Design change / Analysis bug fix / Early stop / Exploratory addition.
**Effect on H1-Hn** = per hypothesis: none / definition changed / data changed / verdict changed (old -> new). If the analysis code changed, give the old and new script sha256 (`templates/check_prereg_hash.py`).

| ID | When (TZ; what was seen) | Type | What changed | Why | Effect on H1-Hn |
|---|---|---|---|---|---|
| D-001 | <Fri 11 Dec 18:10 IST; before any confirmatory call> | <Infra> | <exact change, file and line or parameter, old -> new> | <reason> | <None> |
| A-001 | <date time; ...> | Exploratory addition | <what is run, n, arms> | <reason> | None: H1-Hn unchanged. Prediction, written before the data: <...> |

Report rule: every row appears in the report's deviations appendix; any row whose effect is not "None" is also named in the main text next to the hypothesis it touches.
