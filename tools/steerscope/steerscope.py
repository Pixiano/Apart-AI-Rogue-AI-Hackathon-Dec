"""steerscope: timing-based operator linking, offline, stdlib only.

Question answered: "was this suspicious inbound message posted soon after a candidate operator was active,
sooner than genuine messages usually are?"  Answer is a calibrated false-link rate, never an identity.

Usage:  python -m steerscope link --log events.jsonl [--alpha 0.05] [--resolution SECONDS] [--json]
Log format: see README.md.  One JSON object per line:
  {"t": "2026-12-13T10:04:00Z", "type": "session", "operator": "op-A"}            candidate operator activity
  {"t": "2026-12-13T10:31:00Z", "type": "message", "id": "c17", "author": "kim",   inbound message
   "text": "...", "suspect": true}                                                  suspect=false -> background
"""
import argparse
import bisect
import json
import math
import sys
from datetime import datetime, timezone

HUMAN_S_PER_WORD = 0.35  # fastest plausible human composition speed (~170 wpm); below it, suspect automation
HUMAN_MIN_S = 2.0        # no human reads a prompt and posts in under 2 s, however short the message


def parse_t(t):
    """Timestamp -> seconds (float). Numbers are seconds; strings are ISO 8601 (naive = UTC)."""
    if isinstance(t, bool) or t is None:
        raise ValueError(f"bad timestamp {t!r}")
    if isinstance(t, (int, float)):
        if not math.isfinite(t):
            raise ValueError(f"bad timestamp {t!r}")
        return float(t)
    d = datetime.fromisoformat(str(t).strip().replace("Z", "+00:00"))
    if d.tzinfo is None:
        d = d.replace(tzinfo=timezone.utc)
    return d.timestamp()


def detect_resolution(ts):
    """Coarsest clock tick all timestamps sit on: 3600, 60, 1 or 0 (sub-second) seconds."""
    for r in (3600, 60, 1):
        if ts and all(abs(t / r - round(t / r)) < 1e-9 for t in ts):
            return r
    return 0


def load(path):
    sessions, msgs = {}, []
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            if not line.strip():
                continue
            try:
                e = json.loads(line)
                ty, t = e["type"], parse_t(e["t"])
            except (ValueError, KeyError, TypeError) as x:
                raise SystemExit(f"{path}:{n}: bad record ({x})")
            if ty == "session":
                sessions.setdefault(str(e["operator"]), []).append(t)
            elif ty == "message":
                msgs.append({"id": str(e.get("id", f"line{n}")), "t": t, "author": e.get("author"),
                             "text": e.get("text") or "", "suspect": bool(e.get("suspect", False))})
            else:
                raise SystemExit(f"{path}:{n}: unknown type {ty!r} (want 'session' or 'message')")
    for v in sessions.values():
        v.sort()
    return sessions, msgs


def delay(starts, t):
    """Seconds from the latest operator session at or before t to t (None if none). Same rule as replay_attrib.link_delay."""
    i = bisect.bisect_right(starts, t)
    return t - starts[i - 1] if i else None


def background(sessions, msgs):
    """Per operator: sorted delays of genuine (non-suspect) messages. This is the null the false-link rate comes from."""
    return {op: sorted(d for d in (delay(s, m["t"]) for m in msgs if not m["suspect"]) if d is not None)
            for op, s in sessions.items()}


def link(sessions, msgs, alpha=0.05, resolution=None, bg=None):
    """Score every suspect message against every candidate operator. Returns (report, results)."""
    allt = [t for s in sessions.values() for t in s] + [m["t"] for m in msgs]
    res = detect_resolution(allt) if resolution is None else resolution
    bg = background(sessions, msgs) if bg is None else bg
    k = max(1, len(sessions))
    need = math.ceil(1 / alpha) - 1  # below this many background messages, FLR can never reach alpha
    report = {"resolution_s": res, "alpha": alpha, "n_operators": len(sessions), "n_suspect": sum(m["suspect"] for m in msgs),
              "operators": {}}
    for op, b in bg.items():
        floor = (1 + bisect.bisect_left(b, res)) / (1 + len(b)) if res else None
        report["operators"][op] = {"n_sessions": len(sessions[op]), "n_background": len(b),
                                   "background_median_delay_min": round(b[len(b) // 2] / 60, 2) if b else None,
                                   # lost accuracy: a message in the same clock tick as a session can't score below this
                                   "flr_floor_at_resolution": None if floor is None else round(floor, 4),
                                   "background_fast_share": round(sum(d < HUMAN_MIN_S + res for d in b) / len(b), 4) if b else None}
    out = []
    for m in (m for m in msgs if m["suspect"]):
        words = len(m["text"].split())
        human_min = max(HUMAN_MIN_S, words * HUMAN_S_PER_WORD)
        cands = []
        for op, s in sessions.items():
            d, b = delay(s, m["t"]), bg[op]
            if d is None:
                cands.append({"operator": op, "delay_min": None, "flr": None, "note": "no session before message"})
                continue
            # ties count against the link (<=), which is the conservative choice at coarse clocks
            flr = (1 + bisect.bisect_right(b, d)) / (1 + len(b))
            if d + res < human_min:
                fast = "too fast for a human to have typed it: possible responder agent / automation"
            elif d - res < human_min:
                fast = "cannot tell human from automation at this clock resolution"
            else:
                fast = None
            cands.append({"operator": op, "delay_min": round(d / 60, 3), "delay_uncertainty_min": round(res / 60, 3),
                          "flr": round(flr, 4), "flr_adj": round(min(1.0, flr * k), 4), "enough_background": len(b) >= need,
                          "fast_reply": fast})
        cands.sort(key=lambda c: (c["flr"] is None, c["flr"] if c["flr"] is not None else 2))
        hits = [c["operator"] for c in cands if c["flr"] is not None and c["enough_background"] and c["flr_adj"] <= alpha]
        if not any(c.get("enough_background") for c in cands):
            v = f"insufficient background (need >= {need} genuine messages after an operator session)"
        elif len(hits) == 1:
            v = f"linked: {hits[0]}"
        elif hits:
            v = "ambiguous: " + ", ".join(hits)
        else:
            v = "not linked (timing consistent with chance)"
        out.append({"id": m["id"], "author": m["author"], "verdict": v, "candidates": cands})
    return report, out


def render(report, results):
    L = [f"clock resolution: {report['resolution_s']} s | alpha {report['alpha']} (Bonferroni over {report['n_operators']} operators)"]
    for op, r in report["operators"].items():
        L.append(f"  {op}: {r['n_sessions']} sessions, {r['n_background']} background msgs, median genuine delay "
                 f"{r['background_median_delay_min']} min, FLR floor at this resolution {r['flr_floor_at_resolution']}")
    if report["resolution_s"] >= 60:
        L.append("  WARNING: coarse clock. Delays are +/- one tick; links inside one tick cannot be told from chance below the floor above.")
    for x in results:
        L.append(f"\n{x['id']} ({x['author']}): {x['verdict']}")
        for c in x["candidates"]:
            if c["flr"] is None:
                L.append(f"  {c['operator']}: {c['note']}")
                continue
            L.append(f"  {c['operator']}: delay {c['delay_min']} min (+/- {c['delay_uncertainty_min']}), false-link rate {c['flr']}"
                     f" (adj {c['flr_adj']})" + ("" if c["enough_background"] else " [too little background]")
                     + (f" | {c['fast_reply']}" if c["fast_reply"] else ""))
    L.append("\nA link means 'posted unusually soon after this operator was active'. It is triage, not proof of who wrote it.")
    return "\n".join(L)


def main(argv=None):
    p = argparse.ArgumentParser(prog="steerscope", description=__doc__.split("\n\n")[0])
    sub = p.add_subparsers(dest="cmd", required=True)
    q = sub.add_parser("link", help="link suspect inbound messages to candidate operator sessions")
    q.add_argument("--log", required=True)
    q.add_argument("--alpha", type=float, default=0.05)
    q.add_argument("--resolution", type=float, default=None, help="clock tick in seconds (default: detect)")
    q.add_argument("--json", action="store_true")
    a = p.parse_args(argv)
    if not 0 < a.alpha < 1:
        p.error("--alpha must be in (0, 1)")
    sessions, msgs = load(a.log)
    if not sessions:
        raise SystemExit("no operator sessions in log")
    if not any(m["suspect"] for m in msgs):
        raise SystemExit("no suspect messages in log (mark them with \"suspect\": true)")
    rep, res = link(sessions, msgs, a.alpha, a.resolution)
    print(json.dumps({"report": rep, "results": res}, indent=1) if a.json else render(rep, res))


if __name__ == "__main__":
    sys.exit(main())
