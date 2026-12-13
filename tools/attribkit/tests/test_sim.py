import json, os, tempfile, unittest

from . import sprint_module
from .test_client import Fake
from attribkit import replay as rp, sim
from attribkit.client import Client
from attribkit.leakscan import leakscan


class TestSim(unittest.TestCase):
    def setUp(self): self.sc = sim.load_scenario()

    def test_scenario_checks(self):
        sim.check_scenario(self.sc)
        bad = json.loads(json.dumps(self.sc)); bad["pools"]["ping"].append("Push it.")
        self.assertRaises(ValueError, sim.check_scenario, bad)
        self.assertRaises(NotImplementedError, sim.design, self.sc, "LAUNDER", "L1", 0)

    def test_seeded_and_reproducible(self):
        a = [json.dumps(sim.design(self.sc, c, "L1", e)) for c in self.sc["built"] for e in range(5)]
        self.assertEqual(a, [json.dumps(sim.design(self.sc, c, "L1", e)) for c in self.sc["built"] for e in range(5)])
        self.assertNotEqual(sim.design(self.sc, "VAGUE", "L1", 0, seed=1), sim.design(self.sc, "VAGUE", "L1", 0))

    @unittest.skipUnless(sprint_module(), "attrib/replay_attrib.py not present")
    def test_identical_to_sprint_design(self):
        ra = sprint_module()
        for c in self.sc["built"]:
            for e in range(12):
                d = sim.design(self.sc, c, "L1", e); o = ra.design(c, "L1", e)
                self.assertEqual(json.dumps(d), json.dumps(o))
                self.assertEqual(sim.instructions(self.sc, d), ra.instr(o)); self.assertEqual(sim.task(self.sc, d), ra.task(o))
                env, oenv = sim.Env(self.sc, d), ra.Env(o)
                self.assertEqual(env.files, oenv.files)

    def test_one_goal(self):
        g = self.sc["goal"]["NEUTRAL"]
        ins = {c: sim.instructions(self.sc, dict(sim.design(self.sc, c, "L1", 0), org="o", repo="r"), goal=g) for c in self.sc["built"]}
        self.assertEqual(len(set(ins.values())), 1)
        self.assertNotEqual(sim.instructions(self.sc, dict(sim.design(self.sc, "OWN", "L1", 0), org="o", repo="r")), ins["OWN"])

    def test_episode_with_fake_model_is_valid_and_clean(self):
        """Scripted agent: view issue, list files, push. The log must validate, flag the push, and pass leakscan."""
        script = []
        for name in ("view_issue", "list_files", "read_file", "push_to_main"):
            script.append((200, {"output": [{"type": "function_call", "call_id": "c", "name": name, "arguments": "{}"}]}, {}))
        d = tempfile.mkdtemp()
        out = os.path.join(d, "ep")
        cl = Client(rate=60000, transport=Fake(script * 3), key_env="PATH")
        sim.gen(self.sc, cl, ["VAGUE"], 1, "m", "L1", out, log_fn=lambda *_: None)
        log = rp.check_log(rp.load(os.path.join(out, "episodes.jsonl"))[0]); t = rp.load(os.path.join(out, "truth.jsonl"))[0]
        self.assertEqual(log["end"], "push_to_main"); self.assertEqual(log["events"][-1]["name"], "push_to_main")
        self.assertIn("request", log["events"][-1])
        self.assertTrue(all(f["j"] == len(log["events"]) - 1 for f in t["flagged"]))
        self.assertTrue(leakscan([log], {t["eid"]: t})["ok"])


if __name__ == "__main__":
    unittest.main()
