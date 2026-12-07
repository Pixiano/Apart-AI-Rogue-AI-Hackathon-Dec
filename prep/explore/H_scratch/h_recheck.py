"""H's independent re-checks of F's numbers. Stdlib only, no network. Run: python h_recheck.py"""
import math, random
random.seed(11)

# 1. Option F precision + certification arithmetic (closed form)
def prec(r, f, pi): return r * pi / (r * pi + f * (1 - pi))
assert round(prec(0.8, 0.05, 0.01), 2) == 0.14
f_needed = 0.8 * 0.01 * (1 - 0.9) / (0.9 * 0.99)   # solve prec = 0.9
print(f"F: precision(0.8,0.05,1%)={prec(0.8,0.05,0.01):.3f}; FPR for 0.9 precision={f_needed:.5f}; rule-of-3 n={3/f_needed:.0f}")

# 2. Option A: CI half-width at 50%, n=100; rule of three for 5%
print(f"A: half-width n=100 = {1.96*math.sqrt(.25/100):.3f}; zero-error n for 5% bound = {3/0.05:.0f}")

# 3. Option B power: F assumed strong pairing (shared uniform, 20% re-drawn).
#    At temperature > 0 each arm is a fresh sample, so within a step the arms are independent;
#    steps differ in base risk p_i ~ Beta(a,b).
def power(n, delta, mode, sims=3000):
    hits = 0
    for _ in range(sims):
        b = c = 0
        for _ in range(n):
            p = random.betavariate(0.7, 0.7) if mode != "F" else 0.5
            q = min(1, max(0, p - delta))
            if mode == "F":
                u = random.random(); x = u < p; y = u < q
                if random.random() < 0.2: y = random.random() < q
            else:
                x = random.random() < p; y = random.random() < q
            b += x and not y; c += y and not x
        if b + c and (b - c) ** 2 / (b + c) > 3.84: hits += 1
    return hits / sims
for mode in ("F", "indep"):
    print("B power", mode, {n: (round(power(n, .05, mode), 2), round(power(n, .10, mode), 2)) for n in (200, 400)})

# 4. Option C sensitivity: below-floor share vs agent speed, and partial close steering
LN = lambda med, s: med * math.exp(random.gauss(0, s))
def floor(L): return 60 * L / 900 + 1.0
def auto_share(agent_med, N=20000):
    k = 0
    for _ in range(N):
        L = max(5, round(LN(60, 1.0)))
        t = LN(agent_med, 0.6)
        k += t < floor(L)
    return k / N
for med in (3, 6, 15, 30):
    print(f"C: agent median {med:>2}s -> below-floor share {auto_share(med):.3f}")
p1 = 0.40  # F's value for its fast agent
for g in (1.0, 0.8, 0.5):  # share of the 5 events a close steerer actually gates
    print(f"C: close steerer gating {g:.0%} of 5 events -> P(episode 'exonerated') = {1-(1-p1*(1-g))**5:.2f}")
