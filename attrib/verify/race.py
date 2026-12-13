"""B: pilot/api.py ledger race. Two processes call api.call() on a TEMP ledger; network is stubbed (no request leaves the machine,
the real key is never read: a dummy is set in the worker). Variants: original _save, atomic-replace _save, atomic + lock file.
Run: python -I attrib/verify/race.py -> attrib/verify/race.json"""
import json, os, subprocess, sys, time
V_DIR = os.path.dirname(os.path.abspath(__file__)); PILOT = os.path.join(os.path.dirname(os.path.dirname(V_DIR)), "pilot")
N = 400

if len(sys.argv) > 1:  # worker: race.py LEDGER VARIANT START_AT
    sys.path.insert(0, PILOT); import api, urllib.request  # noqa: E401
    os.environ["ADAPTION_API_KEY"] = "dummy-not-a-key"
    api.LEDGER, api.RATE, api.CAP_CALLS, api.CAP_USD = sys.argv[1], 10 ** 9, 10 ** 9, 1e9
    def boom(*a, **k): raise OSError("stubbed: no network in race test")
    api.urllib.request.urlopen = boom
    var = sys.argv[2]
    if var in ("atomic", "atomic_lock"):
        def _save(l):  # proposed 1-line fix: write a per-process temp file, then os.replace
            tmp = f"{api.LEDGER}.{os.getpid()}.tmp"; json.dump(l, open(tmp, "w")); os.replace(tmp, api.LEDGER)
        api._save = _save
    if var == "append":  # alternative: append-only ledger, one line per call (O_APPEND small writes do not interleave)
        lg = api.LEDGER + ".log"
        api._ledger = lambda: {"calls": sum(1 for _ in open(lg)) if os.path.exists(lg) else 0, "usd": 0.0}
        api._save = lambda l: open(lg, "a").write("1\n")
    if var == "atomic_lock":  # cross-process lock around read-modify-write (O_EXCL lock file)
        lk = api.LEDGER + ".lock"
        class XLock:
            def __enter__(s):
                while True:
                    try: s.fd = os.open(lk, os.O_CREAT | os.O_EXCL); return s
                    except (FileExistsError, PermissionError): time.sleep(0.0005)  # Windows: delete-pending lock -> PermissionError
            def __exit__(s, *a): os.close(s.fd); os.remove(lk)
        api._lock = XLock()  # call() uses `with _lock:` around read+increment+save
    while time.time() < float(sys.argv[3]): time.sleep(0.001)
    errs = {}
    for _ in range(N):
        try: api.call({"model": "x"}, retries=0)
        except Exception as e: errs[type(e).__name__] = errs.get(type(e).__name__, 0) + 1
    print(json.dumps(errs)); sys.exit(0)

R = {}
for var in ("original", "atomic", "atomic_lock", "append"):
    L = os.path.join(V_DIR, f"_race_ledger_{var}.json"); json.dump({"calls": 0, "usd": 0.0}, open(L, "w"))
    t0 = time.time() + 2
    ps = [subprocess.Popen([sys.executable, "-I", __file__, L, var, str(t0)], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True) for _ in range(2)]
    outs = [p.communicate() for p in ps]
    try: final = sum(1 for _ in open(L + ".log")) if var == "append" else json.load(open(L))["calls"]
    except Exception as e: final = f"unreadable: {e!r}"
    R[var] = {"expected_calls": 2 * N, "ledger_calls": final, "lost": (2 * N - final) if isinstance(final, int) else None,
              "worker_exceptions": [o[0].strip() or o[1].strip()[-200:] for o in outs]}
    for f in os.listdir(V_DIR):
        if f.startswith(f"_race_ledger_{var}"): os.remove(os.path.join(V_DIR, f))
json.dump(R, open(os.path.join(V_DIR, "race.json"), "w"), indent=1); print(json.dumps(R, indent=1))
