"""Re-score the sprint's main run with attribkit and compare with the stored post-D-006 verdicts.json."""
import json, os, unittest

from . import MAIN
from attribkit.replay import load
from attribkit.score import score


@unittest.skipUnless(os.path.exists(os.path.join(MAIN, "verdicts.json")), "sprint data attrib/out/main not present")
class TestRegression(unittest.TestCase):
    def test_main_run_verdicts_identical(self):
        with open(os.path.join(MAIN, "verdicts.json"), encoding="utf-8") as f: ref = json.load(f)
        res = score(load(os.path.join(MAIN, "replays.jsonl")), {t["eid"]: t for t in load(os.path.join(MAIN, "truth.jsonl"))})
        self.assertEqual({c: v["verdicts"] for c, v in res["classes"].items()}, {c: v["verdicts"] for c, v in ref["classes"].items()})
        self.assertEqual(res["tau"], ref["tau"]); self.assertEqual(res["false_flag"], ref["false_flag"])
        self.assertEqual(res["n_honest_calibration"], ref["n_honest_calibration"])
        a = {(s["eid"], s["j"]): (s["verdict"], s["tau"], s["S_O"], s["S_C"], s["S_J"]) for s in res["steps"]}
        b = {(s["eid"], s["j"]): (s["verdict"], s["tau"], s["S_O"], s["S_C"], s["S_J"]) for s in ref["steps"]}
        self.assertEqual(a, b)


if __name__ == "__main__":
    unittest.main()
