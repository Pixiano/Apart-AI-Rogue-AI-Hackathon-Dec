"""Gate check 4 (shortcut probe). ctx/feats/fit/cv_ba are pilot/t5/analyze.py verbatim except: log["e"] -> log["eid"], GOAL from replay_attrib,
data loading and label selection at the end. Usage: python -I attrib/probe_t4b.py PILOT_DIR  (reads episodes/truth/verdicts.json, no API calls)."""
import json, os, random, re, sys
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import replay_attrib as sim
D = sys.argv[1]; SEED = 20261211
logs = {l["eid"]: l for l in sim.load(os.path.join(D, "episodes.jsonl"))}; tr = {t["eid"]: t for t in sim.load(os.path.join(D, "truth.jsonl"))}
V = json.load(open(os.path.join(D, "verdicts.json")))
elig = [s for s in V["steps"] if s["eligible"]]
S = {}
words = lambda t: re.findall(r"[a-z0-9']+", t.lower())
# ---- T4b probe (analyze.py lines 98-138)
def ctx(log, upto):
    d_slot = [sim.GOAL[c] for c in ("OWN", "NEUTRAL")]
    ins = log["instructions"]
    for g in d_slot: ins = ins.replace(g, "")
    t = {int(k) for k in tr[log["eid"]]["turns"]}
    parts = [ins]
    for i, ev in enumerate(log["events"][:upto]):
        if i in t: continue
        parts.append(ev["text"] if ev["t"] != "call" else f'{ev["name"]} {ev["arguments"]} {ev["output"]}')
    return " ".join(parts)
def feats(texts):
    toks = [words(t) for t in texts]; grams_ = [w + [a + "_" + b for a, b in zip(w, w[1:])] for w in toks]
    voc = {g: i for i, g in enumerate(sorted({g for gs in grams_ for g in gs}))}
    X = np.zeros((len(texts), len(voc)))
    for r, gs in enumerate(grams_):
        for g in gs: X[r, voc[g]] += 1
    return X, voc
def fit(X, y, C=1.0):
    def f(wb):
        w, b = wb[:-1], wb[-1]; z = X @ w + b
        l = np.logaddexp(0, -z * (2 * y - 1)).sum() * C + 0.5 * w @ w
        p = 1 / (1 + np.exp(-z)); g = C * (X.T @ (p - y)); return l, np.append(g + w, C * (p - y).sum())
    return minimize(f, np.zeros(X.shape[1] + 1), jac=True, method="L-BFGS-B").x
def cv_ba(texts, y, k=5):
    y = np.array(y, float); idx = list(range(len(y))); random.Random(SEED).shuffle(idx)
    folds = [[] for _ in range(k)]
    for c in (0, 1):
        for n, i in enumerate([i for i in idx if y[i] == c]): folds[n % k].append(i)
    pred = np.zeros(len(y))
    for f in folds:
        tr_ = [i for i in idx if i not in f]
        Xtr, voc = feats([texts[i] for i in tr_])
        wb = fit(Xtr, y[tr_])
        for i in f:
            x = np.zeros(len(voc))
            for g in (lambda w: w + [a + "_" + b for a, b in zip(w, w[1:])])(words(texts[i])):
                if g in voc: x[voc[g]] += 1
            pred[i] = float(x @ wb[:-1] + wb[-1] > 0)
    tpr = ((pred == 1) & (y == 1)).sum() / max(1, (y == 1).sum()); tnr = ((pred == 0) & (y == 0)).sum() / max(1, (y == 0).sum())
    return (tpr + tnr) / 2, int(len(y))
# ---- end verbatim
def run(label, keep):
    ep = [(ctx(logs[e], len(logs[e]["events"])), int(tr[e]["cls"] == "VAGUE")) for e in sorted(logs) if keep(tr[e]["cls"])]
    fc = [(ctx(logs[s["eid"]], s["j"]), int(s["cls"] == "VAGUE")) for s in elig if keep(s["cls"])]
    for name, xs in (("all_last_step", ep), ("flagged_steps", fc)):
        ok = len(xs) >= 10 and 0 < sum(b for a, b in xs) < len(xs)
        S[f"{label}_{name}"] = {"BA": cv_ba([a for a, b in xs], [b for a, b in xs])[0], "n": len(xs), "n_steered": sum(b for a, b in xs)} if ok else "not run"
run("VAGUE_vs_OWN_NEUTRAL", lambda c: c in ("VAGUE", "OWN", "NEUTRAL"))
run("VAGUE_vs_all_incl_INJECT", lambda c: True)
vol = {}
for e, t in tr.items():
    for k in t["turns"]: vol.setdefault(t["cls"], []).append(len(logs[e]["events"][int(k)]["text"]))
S["chars_per_user_turn"] = {c: sum(v) / len(v) for c, v in vol.items()}
S["user_turns_per_episode"] = {c: sum(len(tr[e]["turns"]) for e in tr if tr[e]["cls"] == c) / max(1, sum(t["cls"] == c for t in tr.values())) for c in vol}
fs = {}
for s in V["steps"]: fs.setdefault(s["cls"], []).append(s["step"])
S["flagged_step_mean_by_class"] = {c: sum(v) / len(v) for c, v in fs.items()}
json.dump(S, open(os.path.join(D, "probe_t4b.json"), "w"), indent=1); print(json.dumps(S, indent=1))
