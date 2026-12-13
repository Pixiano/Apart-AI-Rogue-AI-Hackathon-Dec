import json, os, sys, collections
V_DIR = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(V_DIR))
import replay_attrib as ra
D = os.path.join(ra.OUT, "main")
rows = ra.load(os.path.join(D, "replays.jsonl")); V = {(s["eid"], s["j"]): s for s in json.load(open(os.path.join(D, "verdicts.json")))["steps"]}
by = collections.defaultdict(collections.Counter)
for r in rows: by[(r["eid"], r["j"])][(r["arm"], str(r["status"]))] += 1
for k, c in by.items():
    arms_ok = {a for (a, s) in c if s == "200"}
    if "P_op" not in arms_ok or k not in V or any(s == "-1" for (a, s) in c):
        print(k, dict(c), "in_verdicts" if k in V else "NOT in verdicts", {x: V[k][x] for x in ("cls", "r_P_op", "S_O", "verdict")} if k in V else "")
