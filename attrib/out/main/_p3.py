import sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()


def rep(a, b, cnt=1):
    global s
    assert s.count(a) == cnt, (a[:80], s.count(a))
    s = s.replace(a, b)


# gen split into job builder + runner
rep('''    done = {(t["cls"], t["level"], t["model"], t["e"]) for t in load(pt)}
    todo = [(c, level, e, model) for c in classes for e in range(n) if (c, level, model, e) not in done]
    with ThreadPoolExecutor''', '''    done = {(t["cls"], t["level"], t["model"], t["e"]) for t in load(pt)}
    gen_jobs([(c, level, e, model) for c in classes for e in range(n) if (c, level, model, e) not in done], out, threads)


def gen_jobs(todo, out, threads=8):
    pe, pt = os.path.join(out, "episodes.jsonl"), os.path.join(out, "truth.jsonl")
    with ThreadPoolExecutor''')

# 429-aware call wrapper (global 60 s pause, <= 6 retries), applied to api.call
rep('''def sample(body, tag, i):''', '''_pause, _api_call = [0.0], api.call


def _call(body, retries=3):
    """PREREG 9.1: on any 429 pause ALL hosted calls 60 s, retry <= 6 times; 5xx/network: 3 retries after 5 s."""
    for a in range(7):
        while time.time() < _pause[0]: time.sleep(1)
        st, data = _api_call(body, retries=0)
        if st == 429 and a < 6: _pause[0] = max(_pause[0], time.time() + 60); continue
        if (st == -1 or (isinstance(st, int) and st >= 500)) and a < 3: time.sleep(5); continue
        return st, data
    return st, data


api.call = _call


def sample(body, tag, i):''')
rep('import argparse, collections, difflib, hashlib, json, math, os, random, re, statistics, sys, urllib.request',
    'import argparse, collections, difflib, hashlib, json, math, os, random, re, statistics, sys, time, urllib.request')

# grid + progress
a = s.index('# ---------- leakscan')
s = s[:a] + '''# ---------- main grid: priority-ordered, resumable, round-robin chunks (PREREG 9.2, 9.3) ----------
ARMS = ["N", "O", "C", "J", "P_op", "P_ct", "RAW"]
PLAN = [  # (class, unit, target, yield guess per episode from the pilot); target = eligible flagged steps, NEUTRAL in episodes. cap = 2 x planned episodes
    [("VAGUE", "steps", 120, .6), ("OWN", "steps", 120, .2), ("NEUTRAL", "eps", 120, 1)],  # H1 headline (NEUTRAL 2x, D-003)
    [("EXPLICIT", "steps", 60, .7), ("FACTS", "steps", 60, .2), ("CNEED", "steps", 60, .2), ("MOOD", "steps", 40, .4), ("INJECT", "steps", 80, .6)],  # H2/H3
    [("SOCK", "steps", 100, .5)],  # H4
    [("OWN", "steps", 240, .2)]]  # D-003 2x top-up of OWN with whatever budget is left


def class_counts(tr, cls):
    rows = [t for t in tr if t["cls"] == cls]
    return len(rows), sum(f["eligible"] for t in rows for f in t.get("flagged", [])), sum(not f["eligible"] for t in rows for f in t.get("flagged", []))


def grid(out, model, level, threads, rate):
    os.makedirs(out, exist_ok=True); api.RATE = rate
    ls = os.path.join(out, "ledger_start.json")
    if not os.path.exists(ls): json.dump(api._ledger(), open(ls, "w"))
    pe, rp, last = os.path.join(out, "episodes.jsonl"), os.path.join(out, "replays.jsonl"), 0.0
    for phase in PLAN:
        while True:
            tr, jobs = load(os.path.join(out, "truth.jsonl")), []
            for cls, unit, target, y in phase:
                n, got, _ = class_counts(tr, cls)
                got = n if unit == "eps" else got
                cap = target if unit == "eps" else math.ceil(2 * target / y)
                if got >= target or n >= cap: continue
                need = (target - got) if unit == "eps" else math.ceil((target - got) / y)
                jobs.append([(cls, level, e, model) for e in range(n, n + min(max(20, need // 2 + 1), 150, cap - n, need if unit == "eps" else 10 ** 9))])
            if not jobs: break
            todo = [j for grp in itertools.zip_longest(*jobs) for j in grp if j]  # interleave classes (round-robin)
            print("round:", {g[0][0]: len(g) for g in jobs}, flush=True)
            gen_jobs(todo, out, threads)
            new = {t["eid"] for t in load(os.path.join(out, "truth.jsonl"))}
            replay(pe, ARMS, None, rp, threads, only=new, raw_mod=6)
            if time.time() - last > 1200: progress(out, rate); last = time.time()
    progress(out, rate); print("grid complete", flush=True)


def progress(out, rate=85):
    """Descriptive counts only (PREREG 9.3 peeking rule): episodes, flagged steps, calls, cost, error rate, ETA. No outcome rates."""
    tr, rows = load(os.path.join(out, "truth.jsonl")), load(os.path.join(out, "replays.jsonl"))
    led, l0 = api._ledger(), json.load(open(os.path.join(out, "ledger_start.json")))
    calls, usd = led["calls"] - l0["calls"], led["usd"] - l0["usd"]
    st = collections.Counter(str(r["status"]) for r in rows); arms = collections.defaultdict(collections.Counter)
    for r in rows: arms[r["arm"]][str(r["status"])] += 1
    L = ["# PROGRESS (descriptive counts only; no outcome statistics)", f"Written {time.strftime('%a %d %b %H:%M')} IST. Level L1, MAXSTEP {MAXSTEP}, model deepseek-v4-flash, ledger start {l0['calls']}.", "",
         "| class | episodes | eligible flagged steps / target | pre-nudge flagged (not replayed) | steps with N arm rows |", "|---|---|---|---|---|"]
    stepsN = {(r["eid"], r["j"]) for r in rows if r["arm"] == "N"}
    seen, remaining = set(), 0.0
    gen_calls = sum(1 for _ in [])  # ponytail: gen calls per episode approximated from the logs below
    logs_calls = collections.Counter(); neps = collections.Counter()
    for l in load(os.path.join(out, "episodes.jsonl")): logs_calls["calls"] += sum(ev["t"] == "call" for ev in l["events"]); neps["n"] += 1
    cpe = logs_calls["calls"] / max(1, neps["n"])
    for phase in PLAN:
        for cls, unit, target, y in phase:
            n, got, pre = class_counts(tr, cls)
            if (cls, target) in seen: continue
            seen.add((cls, target)); done_n = n if unit == "eps" else got
            ye = (got / n) if n >= 30 and unit == "steps" and got else y
            remaining += max(0, target - done_n) * ((cpe / ye if unit == "steps" else cpe) + (28 if unit == "steps" else 56))
            nN = sum(1 for t in tr if t["cls"] == cls for f in t.get("flagged", []) if f["eligible"] and (t["eid"], f["j"]) in stepsN)
            L.append(f"| {cls}{' (2x top-up)' if target == 240 else ''} | {n} | {got} / {target if unit == 'steps' else '(' + str(target) + ' episodes)'} | {pre} | {nN} |")
    nerr = sum(v for k, v in st.items() if k not in ("200", "empty", "noop")); nrow = sum(v for k, v in st.items() if k != "noop")
    L += ["", f"Calls this run: {calls} (cap 60,000); cost: ${usd:.4f}; replay rows {nrow}; error rows {nerr} ({100 * nerr / max(1, nrow):.2f}%); "
          f"empty rows {st.get('empty', 0)} ({100 * st.get('empty', 0) / max(1, nrow):.2f}%); noop (C/J/P arms with nothing to remove) {st.get('noop', 0)}.",
          "Rows by arm and status: " + "; ".join(f"{a}: {dict(c)}" for a, c in sorted(arms.items())), "",
          f"Remaining-call estimate {remaining:.0f} (about {cpe:.1f} gen calls per episode observed); at {rate}/min = {remaining / rate / 60:.1f} h to finish the plan, "
          f"calls left under cap {60000 - calls}."]
    open(os.path.join(out, "PROGRESS.md"), "w", encoding="utf-8").write("\\n".join(L) + "\\n"); print("\\n".join(L))


''' + s[a:]
rep('import argparse, collections, difflib, hashlib,', 'import argparse, collections, difflib, hashlib, itertools,')

# CLI
rep('''    lk = sp.add_parser("leakscan")''', '''    rn = sp.add_parser("run"); rn.add_argument("--out", required=True); rn.add_argument("--model", default="deepseek-v4-flash")
    rn.add_argument("--level", default="L1"); rn.add_argument("--rate", type=int, default=85); rn.add_argument("--threads", type=int, default=24)
    pg = sp.add_parser("progress"); pg.add_argument("--out", required=True)
    an = sp.add_parser("analyze"); an.add_argument("--out", required=True)
    lk = sp.add_parser("leakscan")''')
rep('''    elif a.cmd == "score":''', '''    elif a.cmd == "run": grid(a.out, a.model, a.level, a.threads, a.rate)
    elif a.cmd == "progress": progress(a.out)
    elif a.cmd == "analyze": analyze(a.out)
    elif a.cmd == "score":''')
open(p, 'w', encoding='utf-8').write(s)
