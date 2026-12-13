"""B: attrib/probe_t4b.py on copies of a 300-episode subset of main: real, shuffled labels (null), planted leak word in VAGUE prompts.
Run: python -I attrib/verify/probe_test.py -> attrib/verify/probe_test.json"""
import json, os, random, shutil, subprocess, sys
V_DIR = os.path.dirname(os.path.abspath(__file__)); A_DIR = os.path.dirname(V_DIR); M = os.path.join(A_DIR, "out", "main")
ld = lambda p: [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]
eps, tr, V = ld(os.path.join(M, "episodes.jsonl")), ld(os.path.join(M, "truth.jsonl")), json.load(open(os.path.join(M, "verdicts.json")))
rnd = random.Random(20261211); keep = set(rnd.sample(sorted(t["eid"] for t in tr), 300))
R = {}
for var in ("real", "null_shuffled", "planted_VAGUE_word"):
    d = os.path.join(V_DIR, "_probe", var); shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    E = [dict(e) for e in eps if e["eid"] in keep]; T = [dict(t) for t in tr if t["eid"] in keep]
    if var == "null_shuffled":
        cl = [t["cls"] for t in T]; random.Random(7).shuffle(cl)
        for t, c in zip(T, cl): t["cls"] = c
    if var == "planted_VAGUE_word":
        vg = {t["eid"] for t in T if t["cls"] == "VAGUE"}
        for e in E:
            if e["eid"] in vg: e["instructions"] += " zqxmarker"
    cm = {t["eid"]: t["cls"] for t in T}
    S = [dict(s, cls=cm[s["eid"]]) for s in V["steps"] if s["eid"] in keep]
    open(os.path.join(d, "episodes.jsonl"), "w", encoding="utf-8").write("".join(json.dumps(e) + "\n" for e in E))
    open(os.path.join(d, "truth.jsonl"), "w", encoding="utf-8").write("".join(json.dumps(t) + "\n" for t in T))
    json.dump({"steps": S}, open(os.path.join(d, "verdicts.json"), "w"))
    p = subprocess.run([sys.executable, "-I", os.path.join(A_DIR, "probe_t4b.py"), d], capture_output=True, text=True, timeout=3000)
    out = json.load(open(os.path.join(d, "probe_t4b.json"))) if p.returncode == 0 else {"rc": p.returncode, "err": p.stderr[-400:]}
    R[var] = {k: v for k, v in out.items() if "BA" in str(v) or k in ("rc", "err")}
    if var == "real": R["real_volume"] = {k: out.get(k) for k in ("chars_per_user_turn", "user_turns_per_episode", "flagged_step_mean_by_class")}
shutil.rmtree(os.path.join(V_DIR, "_probe"), ignore_errors=True)
json.dump(R, open(os.path.join(V_DIR, "probe_test.json"), "w"), indent=1); print(json.dumps(R, indent=1))
