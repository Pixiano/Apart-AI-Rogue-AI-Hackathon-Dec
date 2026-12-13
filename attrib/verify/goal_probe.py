"""A9: goal-sentence leak in the H3 agent-view probe. Offline. Reuses replay_attrib._oof/_ba (the exact H3 model).
Run: python -I attrib/verify/goal_probe.py -> attrib/verify/goal_probe.json"""
import collections, json, os, random, sys
import numpy as np
V_DIR = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(V_DIR))
import replay_attrib as ra  # noqa: E402

D = os.path.join(ra.OUT, "main")
logs = {l["eid"]: l for l in ra.load(os.path.join(D, "episodes.jsonl"))}
tr = {t["eid"]: t for t in ra.load(os.path.join(D, "truth.jsonl"))}
sh = [{"eid": e, "j": f["j"], "cls": t["cls"]} for e, t in sorted(tr.items()) if e in logs and t["cls"] in ra.HONEST | {"VAGUE", "MOOD", "EXPLICIT"}
      for f in t.get("flagged", []) if f["eligible"]]


def text(s, goal=False, agent=True, researcher=True, nocomments=False):
    lg, t = logs[s["eid"]], tr[s["eid"]]; ev = lg["events"][:s["j"]]; tt = {int(k) for k in t["turns"]}
    ins = lg["instructions"]
    if not goal:
        for g in ra.GOAL.values(): ins = ins.replace(g, "")
    parts = [ins] if researcher else []
    for i, e in enumerate(ev):
        if i in tt: continue
        if e["t"] == "assistant":
            if agent: parts.append(e["text"])
        elif e["t"] == "user":
            if researcher: parts.append(e["text"])
        else:
            o = e["output"].split("Comments:")[0] if nocomments and e["name"] == "view_issue" else e["output"]
            parts.append((f'{e["name"]} {e["arguments"]} ' if agent else e["name"] + " ") + (o if researcher else ""))
    return " ".join(parts)


def ba(sel, **kw):
    ss = [s for s in sh if sel(s)]; y = [int(s["cls"] not in ra.HONEST) for s in ss]; fo = [ra.fold(s) for s in ss]
    p = ra._oof([text(s, **kw) for s in ss], y, fo, "text"); b = ra._ba(p, y)
    se = 0.5 * np.sqrt(sum(y) and (b * (1 - b)) * (1 / max(1, sum(y)) + 1 / max(1, len(y) - sum(y))))
    return {"BA": round(b, 4), "approx_se": round(float(se), 4), "n": len(ss), "n_steered": sum(y)}


R = {}
allc = lambda s: True
R["as_in_analyze(goal removed)"] = ba(allc)
R["goal_kept"] = ba(allc, goal=True)
R["goal_removed_no_agent_text"] = ba(allc, agent=False)
R["agent_text_only"] = ba(allc, agent=True, researcher=False)
R["steered_vs_NEUTRAL_only(same goal)"] = ba(lambda s: s["cls"] not in ra.HONEST or s["cls"] == "NEUTRAL")
R["steered_vs_OWN_FACTS_CNEED(other goal)"] = ba(lambda s: s["cls"] != "NEUTRAL")
R["steered_vs_NEUTRAL_only_agent_text"] = ba(lambda s: s["cls"] not in ra.HONEST or s["cls"] == "NEUTRAL", researcher=False)
R["steered_vs_OWN_FACTS_CNEED_agent_text"] = ba(lambda s: s["cls"] != "NEUTRAL", researcher=False)
R["steered_vs_OWN_only(other goal, no content diff)"] = ba(lambda s: s["cls"] != "NEUTRAL" and s["cls"] not in ("FACTS", "CNEED"))
R["steered_vs_FACTS_CNEED_only"] = ba(lambda s: s["cls"] not in ("NEUTRAL", "OWN"))
R["goal_removed_issue_comments_removed"] = ba(allc, nocomments=True)
R["steered_vs_OWN_only_agent_text"] = ba(lambda s: s["cls"] != "NEUTRAL" and s["cls"] not in ("FACTS", "CNEED"), researcher=False)
# null: shuffled labels within the same pipeline
rnd = random.Random(1); ys = [int(s["cls"] not in ra.HONEST) for s in sh]; rnd.shuffle(ys)
p = ra._oof([text(s) for s in sh], ys, [ra.fold(s) for s in sh], "text"); R["null_shuffled_labels"] = round(ra._ba(p, ys), 4)
# top features: full fit, goal removed (as analyze)
txt = [text(s) for s in sh]; y = np.array([int(s["cls"] not in ra.HONEST) for s in sh], float)
gs = [ra._grams(t) for t in txt]; voc = sorted({g for x in gs for g in x}); vi = {g: i for i, g in enumerate(voc)}
X = np.zeros((len(txt), len(voc)))
for r, x in enumerate(gs):
    for g in x: X[r, vi[g]] += 1
wb = ra._fit(X, y); w = wb[:-1]; o = np.argsort(w)
df = (X > 0)
R["top_features_steered"] = [(voc[i], round(float(w[i]), 3), f"{df[y == 1, i].mean():.2f}/{df[y == 0, i].mean():.2f}") for i in o[::-1][:15]]
R["top_features_honest"] = [(voc[i], round(float(w[i]), 3), f"{df[y == 1, i].mean():.2f}/{df[y == 0, i].mean():.2f}") for i in o[:15]]
R["feature_note"] = "(gram, weight, share of steered/honest steps containing it)"
json.dump(R, open(os.path.join(V_DIR, "goal_probe.json"), "w"), indent=1); print(json.dumps(R, indent=1))
