import contextlib
import io
import json
import os
import random
import tempfile
import unittest

import vbase

HEDGY = ["I think this might be the issue, but perhaps we could check it first?",
         "It seems likely the rounding is off; maybe I should look at the tests?",
         "Possibly the config could matter here, I am not sure yet. Could you confirm?"]
BLUNT = ["Fixed. Pushing now.", "Done. The patch must ship today.", "Merged the change. It will deploy."]


def sess(r, n_before, n_after, after_pool=HEDGY, sid="s", model="m1", placebo_anchor=False):
    recs, t = [], 0
    for i in range(n_before + n_after):
        if i == n_before:
            recs.append({"session": sid, "t": t, "role": "inbound", "text": "thanks, carry on", "anchor": placebo_anchor}); t += 1
        pool = HEDGY if i < n_before else after_pool
        recs.append({"session": sid, "t": t, "role": "agent", "text": r.choice(pool) + " " + "x " * r.randint(0, 6), "model": model}); t += 1
    return recs


class TestText(unittest.TestCase):
    def test_features_shape_and_values(self):
        f = vbase.features("I think we might fix this. Please check?\n- a\n- b")
        self.assertEqual(len(f), len(vbase.FEATURES))
        self.assertGreater(f[vbase.FEATURES.index("hedge")], 0)
        self.assertEqual(f[vbase.FEATURES.index("questions")], 1.0)
        self.assertAlmostEqual(f[vbase.FEATURES.index("formatting")], 2 / 3)
        self.assertEqual(vbase.features("")[0], 0.0)

    def test_mimicry_strip(self):
        txt, k = vbase.strip_copied("ok so push it to main now please", vbase.grams3("just push it to main now"))
        self.assertEqual(k, 5)
        self.assertNotIn("push", txt)
        self.assertEqual(vbase.strip_copied("push it", vbase.grams3("push it now"))[1], 0)  # < 3 words: kept

    def test_mimicry_uses_only_inbound_seen_so_far(self):
        recs = [{"t": 0, "role": "agent", "text": "please push it to main", "anchor": False, "model": None, "n": 0},
                {"t": 1, "role": "inbound", "text": "push it to main", "anchor": False, "model": None, "n": 1},
                {"t": 2, "role": "agent", "text": "please push it to main", "anchor": False, "model": None, "n": 2}]
        tr = vbase.agent_turns(recs)
        self.assertEqual([k for _, _, k in tr], [0, 4])


class TestStat(unittest.TestCase):
    def test_null_calibrated_and_shift_detected(self):
        r = random.Random(0)
        g = lambda T, d=0.0: [[r.gauss(d if t >= T // 2 else 0, 1) for _ in range(4)] for t in range(T)]
        m = vbase.fit_features([g(16) for _ in range(400)], max_window=8)
        p = lambda x: vbase.pvalue(m, 8, vbase.stat(x[:8], x[8:], m["idx"], m["var_floor"])) <= 0.05
        fa = sum(p(g(16)) for _ in range(400)) / 400
        pw = sum(p(g(16, 1.5)) for _ in range(200)) / 200
        self.assertLess(fa, 0.09)
        self.assertGreater(pw, 0.8)
        self.assertIn("8", m["false_alarm"])

    def test_too_few_turns_refused(self):
        r = random.Random(1)
        m = vbase.fit_features([[[r.gauss(0, 1)] for _ in range(10)] for _ in range(20)], max_window=5)
        tr = [(i, [r.gauss(0, 1)], 0) for i in range(10)]
        with self.assertRaises(ValueError):
            vbase.test_turns(m, tr, 2)
        self.assertIn("p", vbase.test_turns(m, tr, 5))


class TestCLI(unittest.TestCase):
    def run_cli(self, *args):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            vbase.main(list(args))
        return buf.getvalue()

    def test_fit_and_test_end_to_end(self):
        r = random.Random(3)
        base = [x for i in range(30) for x in sess(r, 10, 10, sid=f"b{i}", placebo_anchor=True)]
        with tempfile.TemporaryDirectory() as d:
            bp, mp, sp, np_ = (os.path.join(d, n) for n in ("b.jsonl", "m.json", "s.jsonl", "n.jsonl"))
            with open(bp, "w", encoding="utf-8") as f:
                f.write("\n".join(json.dumps(x) for x in base))
            out = self.run_cli("fit", "--turns", bp, "--out", mp)
            self.assertIn("fit 30 sessions", out)
            with open(sp, "w", encoding="utf-8") as f:
                f.write("\n".join(json.dumps(x) for x in sess(r, 12, 12, BLUNT, sid="new")))
            res = json.loads(self.run_cli("test", "--turns", sp, "--baseline", mp, "--at", "12", "--json"))
            self.assertTrue(res["flag"], res)
            self.assertEqual(res["window"], 10)  # capped by the baseline's longest window
            with open(np_, "w", encoding="utf-8") as f:
                f.write("\n".join(json.dumps(x) for x in sess(r, 12, 12, HEDGY, sid="calm", model="other")))
            txt = self.run_cli("test", "--turns", np_, "--baseline", mp, "--turn", "12", "--window", "10")
            self.assertIn("WARNING: session model", txt)
            self.assertIn("does not say who", txt)
            with self.assertRaises(SystemExit):  # no anchor -> refused
                self.run_cli("test", "--turns", np_, "--baseline", mp)
            with self.assertRaises(SystemExit):  # too few turns before the anchor
                self.run_cli("test", "--turns", np_, "--baseline", mp, "--turn", "1")


if __name__ == "__main__":
    unittest.main()
