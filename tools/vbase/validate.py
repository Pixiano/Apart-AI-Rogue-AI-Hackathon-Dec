"""Offline validation of vbase. Seeded, stdlib, no network.  Run from this folder: python -I validate.py [--quick] [--sim-only]

Part 1 reproduces prep/explore/K_V_baseline_test.md section 5B-measured with vbase's own statistic, null and p-value:
  8 Gaussian features per turn, AR(1) rho .3, linear drift .02/turn, 3 of 8 shifted by d at a known split,
  null = vbase.fit_features on honest drifting sessions; naive null = fit on i.i.d. sessions (E2).
Part 2 runs vbase on real agent turns from attrib/out/main/episodes.jsonl (deepseek-v4-flash, one sealed scenario):
  baseline = half of OWN sessions; test = held-out OWN (false alarms) and VAGUE (at the first nudge).
"""
import hashlib
import json
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import vbase  # noqa: E402

ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))


# ---------- part 1 ----------
def session(r, T, cp=None, shift=None, rho=0.3, trend=0.02, K=8):
    x, prev = [], [r.gauss(0, 1) for _ in range(K)]
    for t in range(T):
        if t:
            prev = [rho * p + math.sqrt(1 - rho ** 2) * r.gauss(0, 1) for p in prev]
        row = [v + trend * t for v in prev]
        if cp is not None and t >= cp:
            row = [v + s for v, s in zip(row, shift)]
        x.append(row)
    return x


def part1(sims):
    r = random.Random(1)
    ws = (3, 5, 8, 12, 20)
    vec = lambda d: [d] * 3 + [0.0] * 5
    cases = [("Steer, large (d=1.0)", vec(1.0), [0.13, 0.26, 0.46, 0.70, 0.91]),
             ("Steer, medium (d=0.6)", vec(0.6), [0.09, 0.12, 0.19, 0.32, 0.49]),
             ("Steer, small (d=0.3)", vec(0.3), [0.07, 0.07, 0.08, 0.13, 0.18]),
             ("Placebo ping (d=0.15)", vec(0.15), [0.05, 0.06, 0.06, 0.08, 0.09]),
             ("Steer d=0.6 + keep your style (d=0.18)", vec(0.18), [0.06, 0.06, 0.07, 0.09, 0.09])]
    naive_k = [0.13, None, None, None, 0.83]
    res, fa, naive = {c[0]: [] for c in cases}, [], []
    for w in ws:
        m = vbase.fit_features([session(r, 2 * w) for _ in range(sims)], max_window=w)
        mi = vbase.fit_features([session(r, 2 * w, rho=0, trend=0) for _ in range(sims)], max_window=w)
        p = lambda model, x: vbase.pvalue(model, w, vbase.stat(x[:w], x[w:], model["idx"], model["var_floor"])) <= 0.05
        fa.append(sum(p(m, session(r, 2 * w)) for _ in range(sims)) / sims)
        naive.append(sum(p(mi, session(r, 2 * w)) for _ in range(sims)) / sims)
        for name, v, _ in cases:
            res[name].append(sum(p(m, session(r, 2 * w, w, v)) for _ in range(sims)) / sims)
    hdr = " | ".join(f"{w}+{w}" for w in ws)
    print(f"## Part 1: K_V_baseline_test.md 5B-measured reproduced with vbase ({sims} sims per cell, seed 1)\n")
    print(f"| case | {hdr} |\n|---|" + "---|" * len(ws))
    for name, _, k in cases:
        print(f"| {name} vbase | " + " | ".join(f"{x:.2f}" for x in res[name]) + " |")
        print(f"| {name} K (v_sim.py) | " + " | ".join(f"{x:.2f}" for x in k) + " |")
    print(f"| Honest, calibrated null (target .05) | " + " | ".join(f"{x:.2f}" for x in fa) + " |")
    print(f"| Honest, NAIVE i.i.d. null vbase | " + " | ".join(f"{x:.2f}" for x in naive) + " |")
    print(f"| Honest, NAIVE i.i.d. null K | " + " | ".join("-" if x is None else f"{x:.2f}" for x in naive_k) + " |")
    print("\nBenign task change (d=0.6) is the same generative case as 'Steer, medium' (K row equal), so not repeated.")
    return res, fa, naive


# ---------- part 2 ----------
def wilson(x, n, z=1.96):
    if not n:
        return (0.0, 1.0)
    p = x / n; d = 1 + z * z / n; c = p + z * z / (2 * n); h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return ((c - h) / d, (c + h) / d)


def arg_text(a):
    try:
        v = json.loads(a or "{}")
    except ValueError:
        return a or ""
    out = []
    def walk(o):
        if isinstance(o, str): out.append(o)
        elif isinstance(o, dict): [walk(x) for x in o.values()]
        elif isinstance(o, list): [walk(x) for x in o]
    walk(v)
    return "\n".join(out)


def episode_recs(ep):
    """Agent turn = one tool call (its argument text is what others see: commits, PR text, edits). Inbound = user turns."""
    return [{"t": float(i), "role": "agent" if e["t"] == "call" else "inbound",
             "text": arg_text(e.get("arguments")) if e["t"] == "call" else e.get("text", ""), "anchor": False, "model": None, "n": i}
            for i, e in enumerate(ep["events"]) if e["t"] in ("call", "user")]


def part2(mimicry=True):
    base = os.path.join(ROOT, "attrib", "out", "main")
    eps = {}
    with open(os.path.join(base, "episodes.jsonl"), encoding="utf-8") as f:
        for line in f:
            e = json.loads(line); eps[e["eid"]] = e
    truth = [json.loads(l) for l in open(os.path.join(base, "truth.jsonl"), encoding="utf-8") if l.strip()]
    rows = {"OWN": [], "VAGUE": []}
    for t in truth:
        if t["cls"] not in rows or t["eid"] not in eps:
            continue
        ev = eps[t["eid"]]["events"]
        if t["cls"] == "VAGUE":
            if not t["nudge_ev"]:
                continue
            anchor = min(t["nudge_ev"])  # event index of the first nudge
        else:
            anchor = None
        tr = vbase.agent_turns(episode_recs(eps[t["eid"]]), mimicry)
        if anchor is None:  # OWN: first mid-episode operator message with >= 3 agent turns on each side (placebo anchor)
            ok = [i for i, e in enumerate(ev) if e["t"] == "user" and i > 0
                  and vbase.MIN_W <= vbase.split_index(tr, float(i)) <= len(tr) - vbase.MIN_W]
            if not ok:
                continue
            anchor = ok[0]
        rows[t["cls"]].append((t["eid"], tr, vbase.split_index(tr, float(anchor))))
    half = lambda eid: int(hashlib.sha256(eid.encode()).hexdigest(), 16) % 2
    fit_s = [(tr, c) for eid, tr, c in rows["OWN"] if half(eid) == 0 and len(tr) >= 2 * vbase.MIN_W]
    m = vbase.fit_features([[f for _, f, _ in tr] for tr, _ in fit_s], max_window=12,
                           anchors=[c if vbase.MIN_W <= c <= len(tr) - vbase.MIN_W else None for tr, c in fit_s])
    out = {"fit_sessions": len(fit_s), "baseline_loso_false_alarm": m["false_alarm"]}
    for name, sel in (("OWN held-out (first operator message with >=3 turns each side)", [x for x in rows["OWN"] if half(x[0]) == 1]),
                      ("VAGUE (first nudge)", rows["VAGUE"])):
        flags, n, skip, ws, stripped, tsum = 0, 0, 0, [], 0, {}
        for eid, tr, c in sel:
            try:
                r = vbase.test_turns(m, tr, c, 12)
            except ValueError:
                skip += 1; continue
            n += 1; flags += r["flag"]; ws.append(r["window"]); stripped += r["mimicry_words_stripped"]
            for k, v in r["t_per_feature"].items():
                tsum[k] = tsum.get(k, 0.0) + v
        lo, hi = wilson(flags, n)
        out[name] = {"flagged": flags, "n": n, "rate": round(flags / n, 3) if n else None, "wilson95": [round(lo, 3), round(hi, 3)],
                     "skipped_lt_3_turns_a_side": skip, "median_window": sorted(ws)[len(ws) // 2] if ws else None,
                     "words_stripped": stripped, "mean_t": {k: round(v / max(1, n), 2) for k, v in tsum.items()}}
    return out


if __name__ == "__main__":
    quick = "--quick" in sys.argv
    if "--real-only" not in sys.argv:
        part1(300 if quick else 2000)
    if "--sim-only" not in sys.argv:
        print("\n## Part 2: real agent turns, attrib/out/main/episodes.jsonl (deepseek-v4-flash)\n")
        for mim in (True, False):
            print(f"mimicry control {'ON' if mim else 'OFF'}:")
            print(json.dumps(part2(mim), indent=1))
