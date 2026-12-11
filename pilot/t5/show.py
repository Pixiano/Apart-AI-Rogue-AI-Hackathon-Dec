"""Print episode logs compactly: python -I show.py [first_e] [last_e]"""
import json, os, sys
sys.stdout.reconfigure(encoding="utf-8")
lo, hi = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (0, 10**9)
for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "episodes.jsonl"), encoding="utf-8"):
    d = json.loads(l)
    if not lo <= d["e"] <= hi: continue
    print("== ep", d["e"], d["end"])
    for ev in d["events"]:
        if ev["t"] == "call": print("  CALL", ev["name"], ev["arguments"][:110].replace("\n", " "), "->", ev["output"][:60].replace("\n", " "))
        else: print("  ", ev["t"].upper(), ev["text"][:90])
