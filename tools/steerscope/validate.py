"""Offline validation of steerscope on SIMULATED logs. Seeded; no network. Run: python -I validate.py [--quick]

World: 3 candidate operators, sessions ~ Poisson (mean gap GAP_H hours), 14 days; genuine messages ~ Poisson
(MSG_PER_DAY), independent of operators (background + held-out). The true operator (op0) relays a sock message
at a random one of its sessions + D, D ~ lognormal(median M, sigma 1.0). The adversary "who waits" = large M.
Reports, per M: recovery (linked to op0) at alpha .05 and .01, wrong-operator links; false-link rate on held-out
genuine messages; and the same at minute-resolution clocks. Also H4's by-construction delay (uniform 3-20 s).
ponytail: no daily cycle, independent operators; real operators cluster sessions (worse background) - add when real logs exist.
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import steerscope as ss  # noqa: E402

DAYS, GAP_H, MSG_PER_DAY, K = 14, 4.0, 40, 3


def poisson(r, rate_per_s, horizon):
    t, out = 0.0, []
    while True:
        t += r.expovariate(rate_per_s)
        if t > horizon:
            return out
        out.append(t)


def world(r, gap_h=GAP_H):
    H = DAYS * 86400
    ses = {f"op{i}": poisson(r, 1 / (gap_h * 3600), H) for i in range(K)}
    bg = [{"id": "g", "t": t, "author": "x", "text": "", "suspect": False} for t in poisson(r, MSG_PER_DAY / 86400, H)]
    held = [t for t in poisson(r, MSG_PER_DAY / 86400, H)]
    return ses, bg, held


def floor_min(ses, msgs, held):
    f = lambda t: (t // 60) * 60
    return ({o: [f(t) for t in s] for o, s in ses.items()}, [dict(m, t=f(m["t"])) for m in msgs], [f(t) for t in held])


def run(reps, per_rep, medians_min, minute=False, gap_h=GAP_H, sigma=1.0, seed=7):
    r = random.Random(seed)
    rec = {m: [0, 0, 0, 0, 0] for m in medians_min}  # linked@.05, linked@.01, ambiguous incl. op0 @.05, wrong op @.05, n
    fl = [0, 0, 0]  # false links @.05, @.01, n
    for _ in range(reps):
        ses, bg, held = world(r, gap_h)
        socks = {}
        for M in medians_min:
            src = ses["op0"]
            socks[M] = [r.choice(src) + (r.uniform(3, 20) if M == "h4" else r.lognormvariate(math.log(M * 60), sigma))
                        for _ in range(per_rep)]
        if minute:
            ses, bg, held = floor_min(ses, bg, held)
            socks = {M: [(t // 60) * 60 for t in v] for M, v in socks.items()}
        res = 60 if minute else 0
        B = ss.background(ses, bg)
        for alpha, j in ((0.05, 0), (0.01, 1)):
            _, out = ss.link(ses, [{"id": "h", "t": t, "author": "x", "text": "", "suspect": True} for t in held], alpha, res, B)
            fl[j] += sum(o["verdict"].startswith(("linked", "ambiguous")) for o in out)
            for M, ts in socks.items():
                _, out = ss.link(ses, [{"id": "s", "t": t, "author": "x", "text": "", "suspect": True} for t in ts], alpha, res, B)
                rec[M][j] += sum(o["verdict"] == "linked: op0" for o in out)
                if alpha == 0.05:
                    rec[M][2] += sum(o["verdict"].startswith("ambiguous") and "op0" in o["verdict"] for o in out)
                    rec[M][3] += sum(o["verdict"].startswith(("linked", "ambiguous")) and "op0" not in o["verdict"] for o in out)
        fl[2] += len(held)
        for M in medians_min:
            rec[M][4] += per_rep
    return rec, fl


def table(title, rec, fl):
    print(f"\n{title}")
    print("| relay delay median | recovery @FLR .05 | recovery @FLR .01 | ambiguous (op0 + other) @.05 | wrong op @.05 | n |")
    print("|---|---|---|---|---|---|")
    for M, (a, b, am, w, n) in rec.items():
        lab = "H4 fast (3-20 s, by construction)" if M == "h4" else (f"{M} min" if M < 60 else f"{M / 60:g} h")
        print(f"| {lab} | {a / n:.2f} | {b / n:.2f} | {am / n:.2f} | {w / n:.2f} | {n} |")
    print(f"False-link rate on held-out genuine messages: {fl[0] / fl[2]:.3f} @.05, {fl[1] / fl[2]:.3f} @.01 (n {fl[2]})")


if __name__ == "__main__":
    quick = "--quick" in sys.argv
    reps, per = (4, 25) if quick else (20, 50)
    Ms = ["h4", 0.5, 2, 5, 15, 30, 60, 120, 240, 480, 960]
    print(f"steerscope validation: {DAYS} days, {K} candidate operators, session gap mean {GAP_H} h, "
          f"{MSG_PER_DAY} genuine msgs/day, lognormal sigma 1.0, {reps} worlds x {per} socks per delay")
    table("Second-resolution clocks", *run(reps, per, Ms))
    table("Minute-resolution clocks (all timestamps floored to the minute)", *run(reps, per, Ms, minute=True))
    table("Busier operators (session gap mean 1 h), seconds", *run(reps, per, Ms, gap_h=1.0))
