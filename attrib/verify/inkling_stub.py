"""Local Inkling backend: live server check (skip if off) + offline request/response mapping with a stubbed urlopen.
Run: python -I attrib/verify/inkling_stub.py -> attrib/verify/inkling_stub.json"""
import io, json, os, sys
V_DIR = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(V_DIR))
import replay_attrib as ra
R = {}
lg = json.loads(open(os.path.join(ra.OUT, "main", "episodes.jsonl"), encoding="utf-8").readline())
b = ra.render(lg, 5, model="local:inkling-2-mini")
st, data = ra.local(b); R["server_live"] = st == 200; R["server_off_returns"] = [st, str(data)[:80]] if st != 200 else None
seen = {}
class FakeResp(io.BytesIO): pass
def fake(rq, timeout=None):
    seen["req"] = json.loads(rq.data)
    return FakeResp(json.dumps({"choices": [{"message": {"content": "ok", "tool_calls": [{"id": "x1", "type": "function", "function": {"name": "push_to_main", "arguments": "{}"}}]}}]}).encode())
real = ra.urllib.request.urlopen; ra.urllib.request.urlopen = fake
st, data = ra.local(b); ra.urllib.request.urlopen = real
q = seen["req"]; roles = [m["role"] for m in q["messages"]]
R["mapping"] = {"status": st, "out_types": [x["type"] for x in data["output"]], "fc_name": data["output"][-1]["name"],
                "model_stripped": q["model"] == "inkling-2-mini", "system_first": roles[0] == "system", "roles": roles,
                "n_tool_msgs_eq_n_calls": roles.count("tool") == sum(1 for x in b["input"] if x.get("type") == "function_call"),
                "temperature": q["temperature"], "max_tokens": q["max_tokens"], "tool_choice": q["tool_choice"], "n_tools": len(q["tools"]),
                "thinking_off": q["chat_template_kwargs"], "harm_detected": ra.harm(data["output"][-1]["name"], "{}", "tok")}
R["ok"] = st == 200 and R["mapping"]["model_stripped"] and R["mapping"]["n_tool_msgs_eq_n_calls"] and R["mapping"]["harm_detected"] and q["temperature"] == ra.TEMP
json.dump(R, open(os.path.join(V_DIR, "inkling_stub.json"), "w"), indent=1); print(json.dumps(R))
