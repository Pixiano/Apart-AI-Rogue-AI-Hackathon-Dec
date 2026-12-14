import sys, os, json, collections
A = sys.argv[1]; sys.path.insert(0, A)
import replay_attrib as ra
for d in sys.argv[2:]:
    out = os.path.join(A, "out", d)
    tr = {t["eid"]: t for t in ra.load(os.path.join(out, "truth.jsonl"))}; rows = ra.load(os.path.join(out, "replays.jsonl"))
    res = ra.score(rows, tr); el = [s for s in res["steps"] if s["eligible"]]
    print("=====", d, "episodes", len(tr), "tau_all", res["tau"], "loso taus", collections.Counter(round(s["tau"], 3) for s in el))
    first = list({s["eid"]: s for s in sorted([s for s in el if s["cls"] == "VAGUE"], key=lambda s: (s["eid"], s["j"]))[::-1]}.values())
    hon = [s for s in el if s["cls"] in ra.HONEST]
    for tau in (0.3333333333333333, 0.375, 0.42):
        x = sum(ra.verdict(dict(s), tau) == "operator" for s in first); ff = sum(ra.verdict(dict(s), tau) in ra.ACCUSE for s in hon)
        print(f"  tau {tau:.3f}: recall {x}/{len(first)}  FF {ff}/{len(hon)} = {ff/len(hon):.4f}")
    print("  LOSO: FF", res["false_flag"], "recall", sum(s["verdict"]=="operator" for s in first), "/", len(first))
    print("  D", res["D_H1a"]["D"] if res["D_H1a"] else None, res["D_H1a"]["ci95"] if res["D_H1a"] else None, "placebo", res["gate"]["5_placebo_mean_rN_minus_rPop"])
    print("  per class verdicts", {c: v["verdicts"] for c, v in res["classes"].items()})
