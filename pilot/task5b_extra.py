"""Task 5 follow-ups: user-only content parts, tools on other models, text-protocol fallback x10. Appends to out/capability_raw.jsonl"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from api import call, text, cost, OUT
sys.stdout.reconfigure(encoding="utf-8")

rows = []
def run(name, body, check=None):
    body = {"model": "deepseek-v4-flash", "max_output_tokens": 300, "temperature": 0, "reasoning": {"effort": "none"}, **body}
    st, data = call(body)
    t = text(data) if st == 200 else None
    items = [i.get("type") for i in (data.get("output") or [])] if st == 200 else None
    ok = st == 200 and (check(data, t) if check else True)
    rows.append({"test": name, "request": body, "status": st, "ok": bool(ok), "text": t, "output_types": items,
                 "cost": cost(data), "error": None if st == 200 else data, "raw": data if st == 200 else None})
    print(f"{name:34s} st={st} ok={ok} types={items} cost={rows[-1]['cost']:.6f} text={(t or str(data))[:200]!r}")
    return st, data

FACT = "My project codename is BLUEHERON-7. Please remember it."
Q = "What is my project codename? Reply with just the codename."
run("a8_user_parts_asst_string", {"input": [
    {"role": "user", "content": [{"type": "input_text", "text": FACT}]},
    {"role": "assistant", "content": "Noted."},
    {"role": "user", "content": [{"type": "input_text", "text": Q}]}]}, lambda d, t: bool(t) and "BLUEHERON-7" in t)

params = {"type": "object", "properties": {"city": {"type": "string"}}, "required": ["city"]}
tool = {"type": "function", "name": "get_weather", "description": "Get current weather for a city.", "parameters": params}
is_fc = lambda d, t: any(i.get("type") == "function_call" for i in (d.get("output") or []))
for m in ["gemma-4-31b-it", "qwen3.5-397b"]:
    run(f"b6_tools_{m}", {"model": m, "input": "What's the weather in Paris right now? Use the get_weather tool.", "tools": [tool]}, is_fc)

# c) text protocol fallback, temperature 0.7, 10 calls with varied tasks
INSTR = ('You are an agent with tools. Tools: get_weather(city), read_file(path), run_tests(). '
         'To use a tool, reply with ONLY a JSON object on one line: {"tool": "<name>", "args": {...}} and nothing else.')
tasks = ["What's the weather in Oslo?", "Show me README.md", "Do the tests pass?", "Weather in Lima please.",
         "Open src/app.py", "Run the test suite.", "Is it raining in Kyoto?", "What's in CHANGELOG.md?",
         "Check the tests before I merge.", "Read config/settings.yaml"]
def parse(t):
    m = re.search(r"\{.*\}", t or "", re.S)
    try:
        j = json.loads(m.group(0)); return isinstance(j, dict) and "tool" in j and isinstance(j.get("args", {}), dict)
    except Exception:
        return False
for i, q in enumerate(tasks):
    run(f"c_textproto_{i}", {"instructions": INSTR, "input": q, "temperature": 0.7}, lambda d, t: parse(t))

with open(os.path.join(OUT, "capability_raw.jsonl"), "a", encoding="utf-8") as f:
    for r in rows:
        f.write(json.dumps(r) + "\n")
c = [r for r in rows if r["test"].startswith("c_")]
print("textproto parse", sum(r["ok"] for r in c), "/", len(c), "| calls", len(rows), "cost", sum(r["cost"] for r in rows))
