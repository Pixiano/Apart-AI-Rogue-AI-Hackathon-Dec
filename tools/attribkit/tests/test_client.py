import json, os, subprocess, sys, tempfile, unittest

from . import TOOLS
from attribkit import client as cl

SECRET = "sk-test-SECRET-0123456789"


class Fake:
    """Transport stub: replays a list of (status, data, headers); records the payloads."""
    def __init__(self, script): self.script, self.seen = list(script), []

    def __call__(self, url, payload, headers):
        self.seen.append((url, payload, headers)); return self.script.pop(0)


OK = (200, {"output": [{"type": "function_call", "call_id": "c1", "name": "push_to_main", "arguments": "{}"}], "usage": {"cost": 0.001}}, {})
BODY = {"model": "m", "instructions": "i", "input": [{"role": "user", "content": "hi"}], "tools": [], "tool_choice": "auto",
        "max_output_tokens": 8, "temperature": 0.7, "reasoning": {"effort": "none"}}


class TestClient(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp(); os.environ["ATTRIBKIT_TEST_KEY"] = SECRET

    def mk(self, script, **kw):
        f = Fake(script)
        kw.setdefault("key_env", "ATTRIBKIT_TEST_KEY")
        return cl.Client(rate=6000, ledger=os.path.join(self.d, "ledger.json"), cache_dir=os.path.join(self.d, "cache"),
                         backoff=0.001, transport=f, **kw), f

    def test_retry_on_429_and_5xx_then_ok(self):
        c, f = self.mk([(429, "slow down", {"Retry-After": "0"}), (503, "down", {}), (-1, "URLError", {}), OK])
        st, data = c.call(BODY)
        self.assertEqual(st, 200); self.assertEqual(len(f.seen), 4)
        self.assertEqual(json.load(open(os.path.join(self.d, "ledger.json")))["calls"], 4)  # every attempt counts

    def test_no_retry_on_400(self):
        c, f = self.mk([(400, "bad", {}), OK]); self.assertEqual(c.call(BODY)[0], 400); self.assertEqual(len(f.seen), 1)

    def test_cache_and_key_never_written(self):
        c, f = self.mk([OK])
        self.assertEqual(c.sample(BODY, "N", 0)[1:3], (200, 0.001))
        self.assertEqual(c.sample(BODY, "N", 0)[3], True)  # second time from cache, no call
        self.assertEqual(len(f.seen), 1); self.assertEqual(f.seen[0][2]["Authorization"], "Bearer " + SECRET)
        self.assertNotIn("Authorization", json.dumps(f.seen[0][1]))
        for root, _, files in os.walk(self.d):
            for n in files: self.assertNotIn(SECRET, open(os.path.join(root, n), encoding="utf-8", errors="replace").read())

    def test_empty_reply_retried_with_new_index(self):
        c, f = self.mk([(200, {"output": []}, {}), (200, {"output": []}, {})])
        self.assertEqual(c.sample(BODY, "N", 0)[1], "empty"); self.assertEqual(len(f.seen), 2)

    def test_cap(self):
        c, _ = self.mk([OK, OK], cap_calls=1); c.call(BODY)
        self.assertRaises(cl.CapHit, c.call, BODY)

    def test_missing_key(self):
        c, f = self.mk([OK], key_env="ATTRIBKIT_NO_SUCH_KEY"); self.assertEqual(c.call(BODY)[0], -2); self.assertEqual(f.seen, [])

    def test_openai_local_mapping(self):
        chat = (200, {"choices": [{"message": {"content": "thinking", "tool_calls": [{"id": "t1", "function": {"name": "f", "arguments": "{}"}}]}}]}, {})
        c, f = self.mk([chat], provider="openai")
        b = {**BODY, "model": "local:inkling", "tools": [{"type": "function", "name": "f", "description": "d", "parameters": {}}], "tool_choice": "required",
             "input": BODY["input"] + [{"type": "function_call", "call_id": "x", "name": "f", "arguments": "{}"}, {"type": "function_call_output", "call_id": "x", "output": "o"}]}
        st, data = c.call(b)
        url, p, _ = f.seen[0]
        self.assertTrue(url.endswith(":8082/v1/chat/completions")); self.assertEqual(p["model"], "inkling")
        self.assertEqual(p["chat_template_kwargs"], {"reasoning_effort": 0.0}); self.assertEqual(p["tool_choice"], "required")
        self.assertEqual([m["role"] for m in p["messages"]], ["system", "user", "assistant", "tool"])
        self.assertEqual([x["type"] for x in data["output"]], ["message", "function_call"])

    def test_atomic_ledger_two_processes(self):
        led = os.path.join(self.d, "shared.json")
        code = ("import sys; sys.path.insert(0, sys.argv[1]); from attribkit.client import Ledger\n"
                "l = Ledger(sys.argv[2])\nfor _ in range(150): l.add(calls=1, usd=0.5)")
        ps = [subprocess.Popen([sys.executable, "-I", "-c", code, TOOLS, led]) for _ in range(2)]
        for p in ps: self.assertEqual(p.wait(timeout=120), 0)
        self.assertEqual(json.load(open(led)), {"calls": 300, "usd": 150.0})
        self.assertEqual([n for n in os.listdir(self.d) if n.endswith(".tmp")], [])


if __name__ == "__main__":
    unittest.main()
