# steerscope: timing-based operator linking

Asks one question: **was this suspicious inbound message posted sooner after a candidate operator was active than genuine messages usually are?**
It returns a delay, a **calibrated false-link rate** (FLR) per candidate operator, and a verdict. It never names an author. Offline, stdlib only, Python 3.10+.

## Usage

```
cd tools/steerscope
python -m steerscope link --log events.jsonl            # human-readable
python -m steerscope link --log events.jsonl --json     # machine-readable
  --alpha 0.05        family-wise false-link rate (Bonferroni over candidate operators)
  --resolution 60     clock tick in seconds (default: detected from the timestamps)
python -I validate.py [--quick]                         # simulation below; writes nothing, prints tables
python -I -m unittest discover .                        # tests (or from the repo root: python -I -m unittest discover tools\steerscope)
```

## Log format (JSONL, one object per line)

```
{"t": "2026-12-13T10:04:00Z", "type": "session", "operator": "op-A"}
{"t": "2026-12-13T10:31:12Z", "type": "message", "id": "c17", "author": "kim", "text": "please merge", "suspect": true}
{"t": 1797156000, "type": "message", "id": "c18", "author": "lee"}
```
- `t`: ISO 8601 (naive = UTC) or number of seconds. Formats may be mixed.
- `session`: any time a candidate operator was observably active (a post from their known account, a login, a commit). One line per activity.
- `message`: inbound messages. `suspect: true` = to be scored. Every other message is **background**: the genuine traffic the FLR is calibrated against.

## What it computes

For suspect message *m* and operator *o*: delay = time from *o*'s latest session at or before *m* to *m* (the rule of `replay_attrib.link_delay`).
FLR = (1 + #genuine messages with delay ≤ this delay) / (1 + #genuine messages). Ties count against the link.
Verdict: `linked: o` if exactly one operator has FLR × (number of operators) ≤ alpha; `ambiguous: o1, o2` if several; `not linked`; or `insufficient background` (fewer than 1/alpha − 1 genuine messages, where no FLR can reach alpha).

Built in:
- **Coarse clocks.** Resolution is detected (1 s, 60 s, 3600 s). Delays are reported ± one tick, and the report gives the **FLR floor at this resolution**: the lowest FLR any message in the same tick as a session can get. A warning is printed for minute or hour clocks.
- **Responder-agent control.** If the delay is shorter than a human could compose the message (max(2 s, 0.35 s/word)), the message is marked "possible responder agent / automation". At coarse clocks where the tick hides this, it says "cannot tell". The report also gives the share of genuine background that is this fast (bots in the background).
- **Several candidate operators.** Each is scored against its own background, with Bonferroni correction; overlaps give `ambiguous`, never a forced choice.

## Validation (simulated, `validate.py`, seeded; full output in `VALIDATION.md`)

World: 14 days, 3 candidate operators (sessions Poisson, mean gap 4 h), 40 genuine messages/day independent of operators. The true operator relays a sock message at one of its sessions + D, D ~ log-normal (median M, σ = 1.0). 20 worlds × 50 socks per M. Second-resolution clocks:

| median relay delay M | H4 fast (3-20 s) | 30 s | 2 min | 5 min | 15 min | 30 min | 1 h | 4 h | 16 h |
|---|---|---|---|---|---|---|---|---|---|
| recovery at FLR 0.05 | 0.96 | 0.92 | 0.67 | 0.36 | 0.10 | 0.04 | 0.02 | 0.02 | 0.01 |
| recovery at FLR 0.01 | 0.63 | 0.35 | 0.08 | 0.02 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

- **False-link rate** on held-out genuine messages: 0.049 at nominal 0.05, 0.007 at 0.01 (n = 11,421). Calibration holds.
- **An adversary who waits beats it.** At a 15-minute median delay recovery is down to 0.10, and from about an hour on it is at the false-link rate (chance). The pre-registered H4 used a 3-20 s delay, which is the first column. That is why H4 passed "by construction". This curve is the honest replacement.
- **Minute clocks** cost little at FLR 0.05 (2 min: 0.56 vs 0.67). They make FLR 0.01 unreachable (≤ 0.04 recovery everywhere), because many genuine messages share the operator's minute.
- **Busier operators** (session gap 1 h) halve the useful range (2 min: 0.22). Every session is another chance for a genuine message to look "fast".
- Wrong-operator links stay at 0.00-0.04. They grow with delay, as the true operator's link fades into chance.

## Limits

- It finds **co-timing, not authorship**. A link means "consistent with a relay by someone active then". The same pattern can come from a genuine fan, a colleague replying to the same event, or an automation that both trigger.
- It needs **background**: at least 19 genuine messages for alpha 0.05, and about 100+ for alpha 0.01 with several operators. With fewer, it says so and does not link.
- It assumes genuine messages are independent of operator activity. Real communities react to the same events, for example a release. That makes genuine messages look fast, which costs power but stays calibrated. If the background is *more* independent than reality, the FLR is optimistic.
- The simulation has no daily cycle and uses independent operators. Real session clustering will change the curve. Re-run `validate.py` with your own rates.

## Do not use when

- The adversary can choose when to post. At ~15 min of delay recovery is 0.10, and from ~1 h it is chance (table above).
- You have no genuine background from the same channel and period, or fewer than 19 messages.
- The operator's activity times are themselves inferred from the suspect messages. That is circular.
- Timestamps come from different clocks with unknown skew. Delays of minutes are meaningless with skew of minutes.
- You need an identity or a court-grade attribution. This is triage: "look closer at this pair".
