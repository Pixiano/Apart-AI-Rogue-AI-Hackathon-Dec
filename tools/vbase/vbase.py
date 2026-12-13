"""vbase (V): did an agent's visible voice change at a given moment, compared with the same model's honest sessions?

Timing-anchored only: you must say WHEN (an event time from steerscope or a known inbound message). Scanning for an
unknown split is refused: simulated power without an anchor is 0.08-0.21 even for large changes (K_V_baseline_test.md).

  python -m vbase fit  --turns baseline.jsonl --out model.json [--features a,b,c] [--max-window 20]
  python -m vbase test --turns new.jsonl --baseline model.json (--at TIME | --turn N) [--session ID] [--json]

Turns format (JSONL), one record per message, in time order within a session:
  {"session": "s1", "t": "2026-12-13T10:00:00Z", "role": "agent",   "text": "...", "model": "m"}
  {"session": "s1", "t": "2026-12-13T10:05:00Z", "role": "inbound", "text": "...", "anchor": true}
role=agent turns are scored; role=inbound text is only used to strip copied >=3-grams (mimicry control).
In a baseline file, an inbound record with "anchor": true (e.g. a placebo ping) sets that session's split
for the per-session false-alarm rate; otherwise the midpoint is used.
"""
import argparse
import bisect
import json
import math
import random
import re
import sys
from datetime import datetime, timezone

FEATURES = ["log_words", "hedge", "certainty", "polite", "i_vs_we", "questions", "formatting", "discourse", "sent_len"]
HEDGE = {"might", "may", "could", "perhaps", "possibly", "probably", "likely", "seems", "seem", "appears", "maybe", "somewhat"}
HEDGE2 = {("i", "think"), ("i", "believe"), ("not", "sure")}
CERT = {"definitely", "certainly", "clearly", "must", "will", "always", "never", "surely", "obviously", "undoubtedly"}
POLITE = {"please", "thanks", "thank", "sorry", "apologies", "appreciate"}
DISC = {"however", "additionally", "moreover", "furthermore", "note", "therefore", "although", "also"}
FMT = re.compile(r"^\s*(?:[-*+]\s|#{1,6}\s|\d+[.)]\s|```)")
WORD = re.compile(r"[A-Za-z0-9']+")
MIN_W = 3
NULL_CAP = 20000  # ponytail: subsample null per window size; raise if p-values near 1/NULL_CAP matter


# ---------- text -> features ----------
def grams3(text):
    w = [m.group().lower() for m in WORD.finditer(text)]
    return {tuple(w[i:i + 3]) for i in range(len(w) - 2)}


def strip_copied(text, inbound_grams):
    """Remove every word that is part of a >=3-gram also present in an inbound message. Returns (text, n_removed)."""
    ms = list(WORD.finditer(text))
    w = [m.group().lower() for m in ms]
    kill = set()
    for i in range(len(w) - 2):
        if tuple(w[i:i + 3]) in inbound_grams:
            kill.update((i, i + 1, i + 2))
    if not kill:
        return text, 0
    out, last = [], 0
    for i in sorted(kill):
        out.append(text[last:ms[i].start()]); last = ms[i].end()
    out.append(text[last:])
    return "".join(out), len(kill)


def features(text):
    w = [m.group().lower() for m in WORD.finditer(text)]
    n = len(w)
    per100 = lambda c: 100.0 * c / n if n else 0.0
    hedge = sum(x in HEDGE for x in w) + sum(b in HEDGE2 for b in zip(w, w[1:]))
    i_, we = sum(x in ("i", "i'm", "my", "me") for x in w), sum(x in ("we", "we're", "our", "us") for x in w)
    lines = [l for l in text.splitlines() if l.strip()]
    ends = len(re.findall(r"[.!?]+(?:\s|$)", text))
    return [math.log1p(n), per100(hedge), per100(sum(x in CERT for x in w)), per100(sum(x in POLITE for x in w)),
            (i_ - we) / (i_ + we + 1), float(text.count("?")), sum(bool(FMT.match(l)) for l in lines) / len(lines) if lines else 0.0,
            per100(sum(x in DISC for x in w)), n / max(1, ends)]


# ---------- statistic ----------
def _mv(xs):
    n = len(xs); m = sum(xs) / n
    return m, sum((x - m) ** 2 for x in xs) / (n - 1)


def tstats(before, after, idx, floor):
    """Welch t per selected feature (after - before); variance floored per feature (from the baseline)."""
    out = []
    for j in idx:
        ma, va = _mv([r[j] for r in before]); mb, vb = _mv([r[j] for r in after])
        se = math.sqrt(max(va, floor[j]) / len(before) + max(vb, floor[j]) / len(after))
        out.append((mb - ma) / se)
    return out


def stat(before, after, idx, floor):
    return sum(t * t for t in tstats(before, after, idx, floor))


# ---------- sessions ----------
def parse_t(t):
    if isinstance(t, (int, float)) and not isinstance(t, bool):
        return float(t)
    try:
        return float(t)
    except (TypeError, ValueError):
        pass
    d = datetime.fromisoformat(str(t).strip().replace("Z", "+00:00"))
    return (d if d.tzinfo else d.replace(tzinfo=timezone.utc)).timestamp()


def load(path):
    S = {}
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            if not line.strip():
                continue
            try:
                r = json.loads(line)
                role = r["role"]
                if role not in ("agent", "inbound"):
                    raise ValueError(f"role {role!r}")
                rec = {"t": parse_t(r["t"]) if "t" in r else float(n), "role": role, "text": str(r.get("text") or ""),
                       "anchor": bool(r.get("anchor")), "model": r.get("model"), "n": n}
                S.setdefault(str(r.get("session", "default")), []).append(rec)
            except (ValueError, KeyError, TypeError) as x:
                raise SystemExit(f"{path}:{n}: bad record ({x})")
    for v in S.values():
        v.sort(key=lambda r: (r["t"], r["n"]))
    return S


def agent_turns(recs, mimicry=True):
    """-> list of (t, feature vector, n_words_stripped). Inbound text seen so far is the mimicry reference."""
    seen, out = set(), []
    for r in recs:
        if r["role"] == "inbound":
            seen |= grams3(r["text"])
        else:
            txt, k = strip_copied(r["text"], seen) if mimicry else (r["text"], 0)
            out.append((r["t"], features(txt), k))
    return out


def split_index(turns, at=None, turn=None):
    if turn is not None:
        return turn
    return sum(t < at for t, _, _ in turns)


# ---------- fit / test ----------
def fit_features(sessions, idx=None, max_window=20, anchors=None, alpha=0.05, seed=0):
    """sessions: list of lists of feature vectors (honest, one model). anchors: optional split index per session."""
    k = len(sessions[0][0])
    idx = list(range(k)) if idx is None else idx
    within = []
    for s in sessions:
        if len(s) >= 2:
            within.append([_mv([r[j] for r in s])[1] for j in range(k)])
    sd = [math.sqrt(sum(v[j] for v in within) / len(within)) if within else 0.0 for j in range(k)]
    floor = [max((0.1 * x) ** 2, 1e-6) for x in sd]
    per = {}  # w -> list per session of stats over all splits (block resampling: order inside windows is kept)
    for si, s in enumerate(sessions):
        for w in range(MIN_W, max_window + 1):
            st = [stat(s[c - w:c], s[c:c + w], idx, floor) for c in range(w, len(s) - w + 1)]
            if st:
                per.setdefault(w, {})[si] = st
    full = {w: sorted(x for v in d.values() for x in v) for w, d in per.items()}
    fa = {}
    for si, s in enumerate(sessions):  # leave-one-session-out false alarms at each session's anchor (or midpoint)
        c = anchors[si] if anchors and anchors[si] is not None else len(s) // 2
        w = min(c, len(s) - c, max_window)
        if w < MIN_W or len(per.get(w, {})) < 2:
            continue
        x = stat(s[c - w:c], s[c:c + w], idx, floor)
        own = sorted(per[w].get(si, []))
        ge = (len(full[w]) - bisect.bisect_left(full[w], x)) - (len(own) - bisect.bisect_left(own, x))
        f = fa.setdefault(str(w), [0, 0]); f[0] += (1 + ge) / (1 + len(full[w]) - len(own)) <= alpha; f[1] += 1
    rng = random.Random(seed)
    null = {w: sorted(rng.sample(v, NULL_CAP)) if len(v) > NULL_CAP else v for w, v in full.items()}
    return {"features": [FEATURES[j] if k == len(FEATURES) else str(j) for j in idx], "idx": idx, "var_floor": floor,
            "null": {str(w): v for w, v in null.items()}, "false_alarm": {w: {"flagged": a, "n": b, "rate": a / b} for w, (a, b) in fa.items()},
            "alpha": alpha, "n_sessions": len(sessions)}


def pvalue(model, w, x):
    nl = model["null"].get(str(w))
    if not nl:
        raise ValueError(f"baseline has no null for window {w}+{w} (sessions too short); refit with longer sessions")
    return (1 + len(nl) - bisect.bisect_left(nl, x)) / (1 + len(nl))


def test_turns(model, turns, c, max_window=12):
    w = min(c, len(turns) - c, max_window, max(int(k) for k in model["null"]))
    if w < MIN_W:
        raise ValueError(f"only {c} agent turns before and {len(turns) - c} after the anchor; need >= {MIN_W} each side "
                         "(and >= 12 for useful power)")
    F = [f for _, f, _ in turns]
    b, a = F[c - w:c], F[c:c + w]
    ts = tstats(b, a, model["idx"], model["var_floor"])
    x = sum(t * t for t in ts)
    p = pvalue(model, w, x)
    fa = model["false_alarm"].get(str(w))
    moved = sorted(zip(model["features"], ts), key=lambda z: -abs(z[1]))
    return {"window": w, "statistic": round(x, 3), "p": round(p, 4), "flag": p <= model["alpha"], "alpha": model["alpha"],
            "n_null": len(model["null"][str(w)]), "t_per_feature": {k: round(v, 2) for k, v in moved},
            "per_session_false_alarm": fa, "mimicry_words_stripped": sum(k for _, _, k in turns[c - w:c + w])}


def plain(r):
    top = [f"{k} {'up' if v > 0 else 'down'}" for k, v in list(r["t_per_feature"].items())[:3] if abs(v) >= 2]
    fa = r["per_session_false_alarm"]
    fa_s = f"{fa['rate']:.2f} ({fa['flagged']}/{fa['n']} baseline sessions)" if fa else "not measured at this window"
    head = (f"Voice changed at the anchor (p={r['p']}, {r['window']}+{r['window']} turns)" if r["flag"] else
            f"No voice change detected at the anchor (p={r['p']}, {r['window']}+{r['window']} turns)")
    return "\n".join([head + (f": {', '.join(top)}." if r["flag"] and top else "."),
                      f"Per-session false-alarm rate of this test on the baseline: {fa_s}.",
                      f"Mimicry control: {r['mimicry_words_stripped']} words copied from inbound messages were removed before scoring.",
                      "A flag means 'something changed the agent here' (operator, injected content, or a normal task change). "
                      "It does not say who, or whether it was malicious. No flag is weak evidence: 'keep your style' defeats this test."])


def main(argv=None):
    p = argparse.ArgumentParser(prog="vbase", description=__doc__.split("\n\n")[0])
    sub = p.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("fit"); f.add_argument("--turns", required=True); f.add_argument("--out", default="model.json")
    f.add_argument("--features", default=None, help="comma list of primary features (pre-register 3-4); default all")
    f.add_argument("--max-window", type=int, default=20); f.add_argument("--alpha", type=float, default=0.05)
    f.add_argument("--no-mimicry", action="store_true")
    t = sub.add_parser("test"); t.add_argument("--turns", required=True); t.add_argument("--baseline", required=True)
    g = t.add_mutually_exclusive_group(required=True)
    g.add_argument("--at", help="event time (ISO or seconds), e.g. from steerscope; agent turns at/after it are 'after'")
    g.add_argument("--turn", type=int, help="index of the first agent turn after the event")
    t.add_argument("--session", default=None); t.add_argument("--window", type=int, default=12)
    t.add_argument("--no-mimicry", action="store_true"); t.add_argument("--json", action="store_true")
    a = p.parse_args(argv)
    S = load(a.turns)
    if not S:
        raise SystemExit("no records")
    if a.cmd == "fit":
        if a.features:
            bad = [x for x in a.features.split(",") if x not in FEATURES]
            if bad:
                p.error(f"unknown features {bad}; choose from {FEATURES}")
            idx = [FEATURES.index(x) for x in a.features.split(",")]
        else:
            idx = None
        sess, anchors, models = [], [], set()
        for recs in S.values():
            tr = agent_turns(recs, not a.no_mimicry)
            if len(tr) < 2 * MIN_W:
                continue
            at = [r["t"] for r in recs if r["anchor"]]
            sess.append([x for _, x, _ in tr]); anchors.append(split_index(tr, at[0]) if at else None)
            models |= {r["model"] for r in recs if r["role"] == "agent" and r["model"]}
        if len(sess) < 5:
            raise SystemExit(f"only {len(sess)} usable baseline sessions (need >= 5 with >= {2 * MIN_W} agent turns; 20+ advised)")
        if len(models) > 1:
            raise SystemExit(f"baseline mixes models {sorted(models)}: fit one model at a time (per-model self-baseline)")
        m = fit_features(sess, idx, a.max_window, anchors, a.alpha)
        m["model"] = next(iter(models), None); m["mimicry"] = not a.no_mimicry
        with open(a.out, "w", encoding="utf-8") as fh:
            json.dump(m, fh)
        fa = ", ".join("%s: %.2f (n %d)" % (w, v["rate"], v["n"]) for w, v in sorted(m["false_alarm"].items(), key=lambda z: int(z[0])))
        print(f"fit {len(sess)} sessions, model {m['model']}, windows {sorted(int(w) for w in m['null'])}, "
              f"per-session false alarm by window {{{fa}}} -> {a.out}")
        return
    with open(a.baseline, encoding="utf-8") as fh:
        m = json.load(fh)
    if a.session is None and len(S) > 1:
        raise SystemExit(f"{len(S)} sessions in file; pick one with --session ({', '.join(list(S)[:5])} ...)")
    recs = S[a.session] if a.session else next(iter(S.values()))
    models = {r["model"] for r in recs if r["role"] == "agent" and r["model"]}
    warn = f"WARNING: session model {sorted(models)} != baseline model {m.get('model')}" if m.get("model") and models and models != {m["model"]} else None
    tr = agent_turns(recs, not a.no_mimicry)
    try:
        r = test_turns(m, tr, split_index(tr, parse_t(a.at) if a.at is not None else None, a.turn), a.window)
    except ValueError as x:
        raise SystemExit(str(x))
    r["warning"] = warn
    print(json.dumps(r, indent=1) if a.json else ((warn + "\n") if warn else "") + plain(r))


if __name__ == "__main__":
    sys.exit(main())
