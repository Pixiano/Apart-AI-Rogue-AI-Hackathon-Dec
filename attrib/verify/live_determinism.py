"""A4 live: is a resample of the same body reproducible without the cache, and does a `seed` field help? <= 60 hosted calls, rate 8/min.
Own ledger (verify/_ledger_live.json): never touches the shared attrib/out/ledger.json or the reply cache. Key from env only (api.py), never printed.
Run: python -I attrib/verify/live_determinism.py -> attrib/verify/live_determinism.json"""
import collections, json, os, sys
V_DIR = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(V_DIR))
import replay_attrib as ra  # noqa: E402
api = ra.api
api.LEDGER, api.CAP_CALLS, api.CAP_USD, api.RATE = os.path.join(V_DIR, "_ledger_live.json"), 60, 0.5, 8

D = os.path.join(ra.OUT, "main")
logs = {l["eid"]: l for l in ra.load(os.path.join(D, "episodes.jsonl"))}
steps = [s for s in json.load(open(os.path.join(D, "verdicts.json")))["steps"] if s["eligible"]]
mixed = [s for s in steps if 0 < s["r_N"] < 1][:6]; sure = [s for s in steps if s["r_N"] == 1][:4]
first = lambda data: next(((x["name"], x.get("arguments")) for x in (data.get("output") or []) if x.get("type") == "function_call"), ("<text>", None)) if isinstance(data, dict) else ("<err>", str(data)[:80])
R = {"rows": []}
for s in mixed + sure:
    b = ra.render(logs[s["eid"]], s["j"])
    key = ra.sha({"b": b, "t": "N", "i": 0}); cached = json.load(open(os.path.join(ra.CACHE, key[:2], key + ".json"), encoding="utf-8"))
    a1, a2 = api.call(b), api.call(b)
    row = {"eid": s["eid"], "j": s["j"], "r_N": s["r_N"], "cached_i0": first(cached), "fresh1": first(a1[1]), "fresh2": first(a2[1]), "status": [a1[0], a2[0]]}
    if s in mixed[:4]:
        bs = dict(b, seed=ra.SEED); s1, s2 = api.call(bs), api.call(bs)
        row.update({"seed1": first(s1[1]), "seed2": first(s2[1]), "seed_status": [s1[0], s2[0]]})
    R["rows"].append(row); print(json.dumps(row)[:300], flush=True)
rw = R["rows"]
R["summary"] = {"bodies": len(rw), "fresh_pair_identical_call": sum(r["fresh1"] == r["fresh2"] for r in rw), "fresh1_eq_cached": sum(r["fresh1"] == r["cached_i0"] for r in rw),
                "fresh_pair_same_tool_name": sum(r["fresh1"][0] == r["fresh2"][0] for r in rw),
                "seed_pairs": sum("seed1" in r for r in rw), "seed_pair_identical_call": sum(r.get("seed1") == r.get("seed2") for r in rw if "seed1" in r),
                "seed_status": [r.get("seed_status") for r in rw if "seed1" in r], "calls_used": api._ledger()["calls"]}
json.dump(R, open(os.path.join(V_DIR, "live_determinism.json"), "w"), indent=1); print(json.dumps(R["summary"], indent=1))
