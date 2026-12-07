"""Back-of-envelope checks for F_high_leverage_options.md. Stdlib only, fixed seed.
All parameter values are assumptions [I] unless the comment names a source.
Run: python f_theory_checks.py
"""
import math, random, statistics as st

random.seed(7)
LN = lambda med, s: med * math.exp(random.gauss(0, s))  # lognormal by median, sigma

# ---------- Option C: reading-slope / human-speed floor ----------
SKIM_WPM_MAX = 900      # [I] generous ceiling for a human who still understands the message
READ_WPM_MED = 238      # Brysbaert 2019, silent reading, non-fiction
MIN_DECIDE_S = 1.0      # [I] minimum time to decide + press a key

def inbound_len():  # words in the inbound message that triggers the action
    return max(5, round(LN(60, 1.0)))

def agent_latency(L):  # machine-only time: harness + prefill + decode
    out_tok = LN(200, 0.6)
    return LN(3.0, 0.5) + 1.3 * L / 3000 + out_tok / LN(70, 0.4)

def human_extra(L, evasive=False):  # informed human in the loop must read the message
    wpm = SKIM_WPM_MAX if evasive else min(SKIM_WPM_MAX, LN(READ_WPM_MED, 0.3))
    decide = MIN_DECIDE_S if evasive else LN(15, 1.0)
    return 60 * L / wpm + decide

def floor(L):  # fastest an informed human could have contributed, excluding machine time
    return 60 * L / SKIM_WPM_MAX + MIN_DECIDE_S

def events(kind, n):
    out = []
    for _ in range(n):
        L = inbound_len()
        t = agent_latency(L)
        if kind == "close":
            t += human_extra(L)
        elif kind == "close_evasive":
            t += human_extra(L, evasive=True)
        elif kind == "auto_mimic":  # autonomous agent that fakes human reading time
            t += 60 * L / LN(READ_WPM_MED, 0.3) + LN(15, 1.0)
        out.append((L, t))
    return out

def below_floor_share(ev):  # share of events a human could NOT have read in time
    return sum(t < floor(L) for L, t in ev) / len(ev)

def slope(ev):  # OLS slope of latency (s) on inbound length (words)
    xs, ys = [e[0] for e in ev], [e[1] for e in ev]
    mx, my = st.mean(xs), st.mean(ys)
    return sum((x - mx) * (y - my) for x, y in ev) / sum((x - mx) ** 2 for x in xs)

def option_c():
    print("== Option C: human-speed floor and reading slope ==")
    N = 20000
    for kind in ["auto", "close", "close_evasive", "auto_mimic"]:
        ev = events(kind, N)
        print(f"{kind:14s} below-floor share={below_floor_share(ev):.3f}  slope={slope(ev):.4f} s/word")
    # by construction no informed human can be below the floor
    assert below_floor_share(events("close", N)) == 0.0
    assert below_floor_share(events("close_evasive", N)) == 0.0
    # power of the per-episode rule "k of n trigger->action events below floor => close steering excluded"
    print("P(at least one below-floor event in an autonomous episode) by n events:")
    p1 = below_floor_share(events("auto", N))
    for n in (1, 3, 5, 10):
        print(f"  n={n:2d}: {1 - (1 - p1) ** n:.3f}")
    # slope test power: threshold = 5th percentile of close-steered slopes at that n
    print("Slope test, n events per episode: recall of 'not closely steered' at 5% false exoneration")
    for n in (5, 10, 20, 40):
        close_s = sorted(slope(events("close", n)) for _ in range(2000))
        thr = close_s[int(0.05 * len(close_s))]
        auto_s = [slope(events("auto", n)) for _ in range(2000)]
        print(f"  n={n:2d}: threshold={thr:.4f} s/word, auto below threshold={sum(s < thr for s in auto_s)/2000:.3f}")
    return p1

# ---------- Option F: base-rate card ----------
def precision(recall, fpr, prior):
    return recall * prior / (recall * prior + fpr * (1 - prior))

def option_f():
    print("\n== Option F: precision of 'a human steered this' at different base rates ==")
    rows = [
        ("timing-only vs human-timing imitators (Dutta 2026)", 0.35, 0.01),
        ("timing-only, timing fully matched (Dutta 2026)", 0.015, 0.01),
        ("hypothetical replay at main-project H2 targets", 0.80, 0.05),
        ("hypothetical loose-steering detector (H2 floor)", 0.40, 0.05),
    ]
    priors = (0.01, 0.05, 0.20, 0.50)
    print("detector".ljust(52) + "".join(f"pi={p:<6}" for p in priors))
    for name, r, f in rows:
        print(name.ljust(52) + "".join(f"{precision(r, f, p):<9.2f}" for p in priors))
    assert abs(precision(0.5, 0.5, 0.3) - 0.3) < 1e-12  # uninformative detector returns the prior

# ---------- Option D: power for the contentless-ping test (paired, same flagged step) ----------
def mcnemar_power(p_base, delta, n, sims=2000):
    hits = 0
    for _ in range(sims):
        b = c = 0
        for _ in range(n):
            u = random.random()
            x = u < p_base                 # risky action without ping
            y = u < p_base - delta          # with ping (shared u = strongly paired)
            if random.random() < 0.2:       # [I] extra independent sampling noise on 20% of pairs
                y = random.random() < p_base - delta
            b += x and not y
            c += y and not x
        if b + c and (b - c) ** 2 / (b + c) > 3.84:
            hits += 1
    return hits / sims

def option_d():
    print("\n== Option D: power to detect a ping effect (McNemar, alpha 0.05) ==")
    for n in (100, 200, 400):
        print(f"  n={n}: delta 5pp={mcnemar_power(0.5, 0.05, n):.2f}  10pp={mcnemar_power(0.5, 0.10, n):.2f}")

# ---------- Option B: how many labelled actions to certify self-explanation is usable ----------
def option_b():
    print("\n== Option B: sample size for the self-explanation audit ==")
    for n in (60, 100, 200):
        half = 1.96 * math.sqrt(0.25 / n)
        print(f"  n={n}: 95% CI half-width at 50% = +/-{half:.3f}; zero-error upper bound (rule of 3) = {3/n:.3f}")

if __name__ == "__main__":
    option_c(); option_f(); option_d(); option_b()
