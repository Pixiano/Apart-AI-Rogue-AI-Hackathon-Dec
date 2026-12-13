import contextlib
import io
import json
import os
import random
import tempfile
import unittest

import steerscope as ss


def msg(t, suspect=False, text="", i="m"):
    return {"id": i, "t": float(t), "author": "a", "text": text, "suspect": suspect}


def world(seed=0, n_bg=200, ops=("A",), gap=3600.0):
    r = random.Random(seed)
    H = 30 * 86400
    ses = {o: sorted(r.uniform(0, H) for _ in range(int(H / gap))) for o in ops}
    return ses, [msg(r.uniform(0, H)) for _ in range(n_bg)]


class TestCore(unittest.TestCase):
    def test_parse_and_resolution(self):
        self.assertEqual(ss.parse_t("1970-01-01T00:01:00Z"), 60.0)
        self.assertEqual(ss.parse_t("1970-01-01T00:01:00"), 60.0)  # naive = UTC
        self.assertEqual(ss.detect_resolution([60.0, 180.0]), 60)
        self.assertEqual(ss.detect_resolution([61.0, 180.0]), 1)
        self.assertEqual(ss.detect_resolution([61.5]), 0)
        for bad in (True, None, float("nan")):
            with self.assertRaises(ValueError):
                ss.parse_t(bad)

    def test_delay_matches_link_delay_rule(self):
        self.assertIsNone(ss.delay([10.0], 5.0))
        self.assertEqual(ss.delay([10.0, 20.0], 20.0), 0.0)  # session at the same instant counts
        self.assertEqual(ss.delay([10.0, 20.0], 25.0), 5.0)

    def test_fast_sock_links_slow_sock_does_not(self):
        ses, bg = world()
        s = ses["A"][100]
        rep, out = ss.link(ses, bg + [msg(s + 30, True, i="fast"), msg(s + 0.5 * 3600 + 7, True, i="late")], resolution=0)
        v = {o["id"]: o["verdict"] for o in out}
        self.assertEqual(v["fast"], "linked: A")
        self.assertTrue(v["late"].startswith("not linked"), v)

    def test_calibration_genuine_messages_rarely_link(self):
        ses, bg = world(seed=1, n_bg=400)
        r = random.Random(2)
        held = [msg(r.uniform(0, 30 * 86400), True) for _ in range(2000)]
        B = ss.background(ses, bg)
        _, out = ss.link(ses, held, 0.05, 0, B)
        rate = sum(o["verdict"].startswith("linked") for o in out) / len(out)
        self.assertLess(rate, 0.075)  # nominal 0.05; binomial slack

    def test_insufficient_background(self):
        ses, bg = world(n_bg=5)
        _, out = ss.link(ses, bg + [msg(ses["A"][3] + 1, True)], resolution=0)
        self.assertTrue(out[0]["verdict"].startswith("insufficient background"))

    def test_multiple_operators_ambiguous_and_bonferroni(self):
        ses, bg = world(seed=3, ops=("A", "B"))
        s = ses["A"][50]
        ses["B"] = sorted(ses["B"] + [s + 5])  # B active 5 s after A: both close to the message
        _, out = ss.link(ses, bg + [msg(s + 20, True)], resolution=0)
        self.assertTrue(out[0]["verdict"].startswith("ambiguous"), out[0]["verdict"])
        for c in out[0]["candidates"]:
            self.assertAlmostEqual(c["flr_adj"], min(1.0, c["flr"] * 2), delta=1e-3)

    def test_responder_agent_flag(self):
        ses, bg = world()
        s = ses["A"][10]
        long = " ".join(["word"] * 60)  # 60 words need >= 21 s for a human
        _, out = ss.link(ses, bg + [msg(s + 5, True, long, "bot"), msg(s + 120, True, long, "human")], resolution=0)
        f = {o["id"]: o["candidates"][0]["fast_reply"] for o in out}
        self.assertIn("possible responder agent", f["bot"])
        self.assertIsNone(f["human"])

    def test_minute_resolution_degrades_and_reports_floor(self):
        ses, bg = world(n_bg=400)
        fl = lambda t: (t // 60) * 60
        ses = {o: [fl(t) for t in v] for o, v in ses.items()}
        bg = [dict(m, t=fl(m["t"])) for m in bg]
        s = ses["A"][10]
        rep, out = ss.link(ses, bg + [msg(s + 0, True, "short reply here", "x")])
        self.assertEqual(rep["resolution_s"], 60)
        self.assertIsNotNone(rep["operators"]["A"]["flr_floor_at_resolution"])
        c = out[0]["candidates"][0]
        self.assertEqual(c["delay_uncertainty_min"], 1.0)
        self.assertIn("cannot tell", c["fast_reply"])

    def test_cli_end_to_end(self):
        ses, bg = world(n_bg=100)
        s = ses["A"][5]
        rows = [{"t": t, "type": "session", "operator": "A"} for t in ses["A"]]
        rows += [{"t": m["t"], "type": "message", "id": f"g{i}", "author": "u"} for i, m in enumerate(bg)]
        rows += [{"t": s + 40, "type": "message", "id": "sock", "author": "new", "text": "please merge now", "suspect": True}]
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "ev.jsonl")
            with open(p, "w", encoding="utf-8") as f:
                f.write("\n".join(json.dumps(x) for x in rows))
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                ss.main(["link", "--log", p, "--json"])
            res = json.loads(buf.getvalue())
            self.assertEqual(res["results"][0]["verdict"], "linked: A")
            with contextlib.redirect_stdout(io.StringIO()) as b2:
                ss.main(["link", "--log", p])
            self.assertIn("linked: A", b2.getvalue())
            with open(p, "a", encoding="utf-8") as f:
                f.write('\n{"t": 1, "type": "bogus"}\n')
            with self.assertRaises(SystemExit):
                ss.main(["link", "--log", p])


if __name__ == "__main__":
    unittest.main()
