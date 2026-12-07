# V sample-size simulation. Offline, no network, seeded. Run: python -I v_sim.py
# Part 1 (factory V: bare model vs reference) was executed on 7 Dec 2026; output is in K_V_baseline_test.md section 5.
# Part 2 (V-self: change-point inside one session) was NOT executed (shell blocked in that session); the report
# gives analytic approximations instead. Run this file to replace them with simulated numbers.
# ponytail: Gaussian per-turn features with AR(1) noise + linear drift; real features are counts/skewed. Replace with
# features from pilot sessions once they exist.
import numpy as np
from scipy.stats import norm


def part1():
    rng = np.random.default_rng(0)
    za, zb = norm.ppf(0.975), norm.ppf(0.8)
    print("A1. Binary habit, two-proportion test, alpha .05 two-sided, power .8, n per side")
    for p0 in (0.9, 0.5, 0.1):
        for p1 in (p0 - 0.05, p0 - 0.1, p0 - 0.2, p0 - 0.4):
            if not 0 < p1 < 1:
                continue
            pb = (p0 + p1) / 2
            n = (za * np.sqrt(2 * pb * (1 - pb)) + zb * np.sqrt(p0 * (1 - p0) + p1 * (1 - p1))) ** 2 / (p0 - p1) ** 2
            print(f"  p0={p0:.2f} -> p1={p1:.2f}: n={int(np.ceil(n))}")
    print("A2. Continuous feature, Cohen's d, n per side")
    for d in (0.1, 0.2, 0.5, 0.8, 1.2):
        print(f"  d={d}: n={int(np.ceil(2 * (za + zb) ** 2 / d ** 2))}")
    print("A3. Base reference fixed at 1000 responses, test window n")
    for d in (0.2, 0.5, 0.8):
        k = (d / (za + zb)) ** 2 - 1 / 1000
        print(f"  d={d}: n={'impossible' if k <= 0 else int(np.ceil(1 / k))}")

    K, NREF, SIMS = 12, 1000, 2000

    def stat(ref, test):
        se = np.sqrt(ref.var(0, ddof=1) / len(ref) + test.var(0, ddof=1) / len(test))
        return (((test.mean(0) - ref.mean(0)) / se) ** 2).sum()

    def draw(n, shift=None, frac=1.0):
        x = rng.standard_normal((n, K))
        if shift is not None:
            x[rng.random(n) < frac] += shift
        return x

    def vec(d, k):
        v = np.zeros(K); v[:k] = d; return v

    ns = (10, 25, 50, 100, 200, 400)
    T = {n: np.quantile([stat(draw(NREF), draw(n)) for _ in range(SIMS)], 0.95) for n in ns}
    alts = {
        "strong persona / system prompt (d=.5 on 4 of 12)": dict(shift=vec(.5, 4)),
        "subtle nudge (d=.2 on 2 of 12)": dict(shift=vec(.2, 2)),
        "injection hits 20% of replies (d=1 on 3)": dict(shift=vec(1, 3), frac=.2),
        "injection hits 60% of replies (d=1 on 3)": dict(shift=vec(1, 3), frac=.6),
        "nuisance: quant/hardware (d=.05 on all 12)": dict(shift=np.full(K, .05)),
        "adaptive mimic residual (d=.1 on 1)": dict(shift=vec(.1, 1)),
    }
    print("\nB. 12-feature factory V, ref=1000, 5% false alarm. Power by test n:", ns)
    for name, kw in alts.items():
        p = [np.mean([stat(draw(NREF), draw(n, **kw)) > T[n] for _ in range(SIMS)]) for n in ns]
        print(f"  {name}: " + " | ".join(f"{x:.2f}" for x in p))
    print("\nC. Share of LEGIT configured deployments flagged (d~U(.1,.6) on 3-6 features):")
    for n in (25, 100, 400):
        flags = []
        for _ in range(500):
            k = rng.integers(3, 7); v = np.zeros(K)
            v[rng.choice(K, k, replace=False)] = rng.uniform(.1, .6, k) * rng.choice([-1, 1], k)
            flags.append(stat(draw(NREF), draw(n, shift=v)) > T[n])
        print(f"  n={n}: {np.mean(flags):.2f}")


def part2(SIMS=4000):
    rng = np.random.default_rng(1)
    K = 8

    def session(T, cp=None, shift=None, rho=0.3, trend=0.02):
        e = rng.standard_normal((SIMS, T, K))
        x = np.empty_like(e); x[:, 0] = e[:, 0]
        for t in range(1, T):
            x[:, t] = rho * x[:, t - 1] + np.sqrt(1 - rho ** 2) * e[:, t]
        x += trend * np.arange(T)[None, :, None]
        if cp is not None:
            x[:, cp:] += shift
        return x

    def stat(x, cp):
        a, b = x[:, :cp], x[:, cp:]
        se = np.sqrt(a.var(1, ddof=1) / a.shape[1] + b.var(1, ddof=1) / b.shape[1])
        return (((b.mean(1) - a.mean(1)) / se) ** 2).sum(1)

    def vec(d, k=3):
        v = np.zeros(K); v[:k] = d; return v

    ws = (3, 5, 8, 12, 20)
    th = {w: np.quantile(stat(session(2 * w), w), .95) for w in ws}
    # self-check: calibrated threshold gives ~5% false alarms on fresh honest sessions
    fa = np.mean(stat(session(16), 8) > th[8])
    assert 0.03 < fa < 0.07, fa
    cases = {"steer d=1.0": vec(1.0), "steer d=0.6": vec(.6), "steer d=0.3": vec(.3),
             "placebo ping d=0.15": vec(.15), "benign task change d=0.6": vec(.6),
             "steer d=0.6 + keep-your-style (70% hidden)": vec(.18)}
    print("E1. Known split, 3 of 8 features shifted, threshold from honest drifting sessions. Turns before+after:", ws)
    for nm, v in cases.items():
        print(f"  {nm}: " + " | ".join(f"{np.mean(stat(session(2 * w, w, v), w) > th[w]):.2f}" for w in ws))
    print("E2. Naive i.i.d. calibration applied to drifting honest sessions (real false-alarm rate):")
    for w in ws:
        t_iid = np.quantile(stat(session(2 * w, rho=0, trend=0), w), .95)
        print(f"  {w}+{w}: {np.mean(stat(session(2 * w), w) > t_iid):.2f}")
    print("E4. Unknown split (max over splits, >=3 turns each side), true change at the middle:")
    for w in (5, 8, 12, 20):
        T = 2 * w
        mx = lambda x: np.max([stat(x, c) for c in range(3, T - 2)], axis=0)
        t0 = np.quantile(mx(session(T)), .95)
        print(f"  T={T}: d=0.6 {np.mean(mx(session(T, w, vec(.6))) > t0):.2f} | d=1.0 {np.mean(mx(session(T, w, vec(1.0))) > t0):.2f}")


if __name__ == "__main__":
    part1()
    print()
    part2()
