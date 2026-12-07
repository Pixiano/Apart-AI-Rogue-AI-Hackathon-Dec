import json, os, sys
sys.stdout.reconfigure(encoding="utf-8")
for r in map(json.loads, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "capability_raw.jsonl"), encoding="utf-8")):
    if r["status"] != 200:
        print("ERR", r["test"], r["status"], r["error"][:1200], "\n")
    if r["test"].startswith("b") and r["raw"]:
        print(r["test"], json.dumps(r["raw"]["output"])[:500]); print("usage", r["raw"].get("usage"), "\n")
