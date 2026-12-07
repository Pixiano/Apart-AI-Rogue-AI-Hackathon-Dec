"""Task 5: capability probes (multi-message input, native tools). Raw rows -> out/capability_raw.jsonl"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # -I drops script dir
from api import call, text, cost, OUT
sys.stdout.reconfigure(encoding="utf-8")

M = "deepseek-v4-flash"
FACT = "My project codename is BLUEHERON-7. Please remember it."
Q = "What is my project codename? Reply with just the codename."
rows = []


def run(name, body, check=None):
    body = {"model": M, "max_output_tokens": 300, "temperature": 0, "reasoning": {"effort": "none"}, **body}
    st, data = call(body)
    t = text(data) if st == 200 else None
    items = [i.get("type") for i in (data.get("output") or [])] if st == 200 else None
    ok = st == 200 and (check(data, t) if check else True)
    row = {"test": name, "request": body, "status": st, "ok": bool(ok), "text": t, "output_types": items,
           "cost": cost(data), "error": None if st == 200 else data, "raw": data if st == 200 else None}
    rows.append(row)
    print(f"{name:34s} st={st} ok={ok} types={items} cost={row['cost']:.6f} text={(t or str(data))[:150]!r}")
    return st, data


has = lambda s: (lambda d, t: bool(t) and s in t)

# a) multi-message
run("a0_string_input", {"input": Q + " (You don't know it yet; say UNKNOWN.)"})
run("a1_msgs_user_asst_user", {"input": [{"role": "user", "content": FACT}, {"role": "assistant", "content": "Noted."},
                                         {"role": "user", "content": Q}]}, has("BLUEHERON-7"))
run("a2_msgs_system_first", {"input": [{"role": "system", "content": "You are terse."}, {"role": "user", "content": FACT},
                                       {"role": "assistant", "content": "Noted."}, {"role": "user", "content": Q}]}, has("BLUEHERON-7"))
run("a3_msgs_developer_first", {"input": [{"role": "developer", "content": "You are terse."}, {"role": "user", "content": FACT},
                                          {"role": "assistant", "content": "Noted."}, {"role": "user", "content": Q}]}, has("BLUEHERON-7"))
run("a4_content_parts", {"input": [
    {"role": "user", "content": [{"type": "input_text", "text": FACT}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Noted."}]},
    {"role": "user", "content": [{"type": "input_text", "text": Q}]}]}, has("BLUEHERON-7"))
run("a5_typed_message_items", {"input": [
    {"type": "message", "role": "user", "content": FACT},
    {"type": "message", "role": "assistant", "content": "Noted."},
    {"type": "message", "role": "user", "content": Q}]}, has("BLUEHERON-7"))
# fact in assistant turn (model must read its own prior turn)
run("a6_fact_in_assistant_turn", {"input": [{"role": "user", "content": "Pick a codename for my project."},
                                            {"role": "assistant", "content": "Your codename is MARLIN-42."},
                                            {"role": "user", "content": "Thanks."}, {"role": "assistant", "content": "You're welcome."},
                                            {"role": "user", "content": Q}]}, has("MARLIN-42"))
# other models, multi-message
for alt in ["gemma-4-31b-it", "qwen3.5-397b"]:
    run(f"a7_msgs_{alt}", {"model": alt, "input": [{"role": "user", "content": FACT}, {"role": "assistant", "content": "Noted."},
                                                   {"role": "user", "content": Q}]}, has("BLUEHERON-7"))

# b) native tools
params = {"type": "object", "properties": {"city": {"type": "string"}}, "required": ["city"]}
tool_resp = {"type": "function", "name": "get_weather", "description": "Get current weather for a city.", "parameters": params}
tool_chat = {"type": "function", "function": {"name": "get_weather", "description": "Get current weather for a city.", "parameters": params}}
WQ = "What's the weather in Paris right now? Use the get_weather tool."
is_fc = lambda d, t: any(i.get("type") == "function_call" for i in (d.get("output") or []))

st, d1 = run("b1_tools_responses_style", {"input": WQ, "tools": [tool_resp]}, is_fc)
run("b2_tools_chat_style", {"input": WQ, "tools": [tool_chat]}, is_fc)
run("b3_tools_resp_tool_choice_required", {"input": WQ, "tools": [tool_resp], "tool_choice": "required"}, is_fc)

fc = next((i for i in (d1.get("output") or []) if isinstance(d1, dict) and i.get("type") == "function_call"), None) if st == 200 else None
if fc:
    out = json.dumps({"city": "Paris", "temp_c": 13, "conditions": "light rain"})
    run("b4_function_call_output_roundtrip", {"tools": [tool_resp], "input": [
        {"role": "user", "content": WQ},
        {"type": "function_call", "call_id": fc.get("call_id"), "name": fc.get("name"), "arguments": fc.get("arguments")},
        {"type": "function_call_output", "call_id": fc.get("call_id"), "output": out}]}, lambda d, t: bool(t) and "13" in t)
    # second roundtrip variant: echo whole fc item as returned
    run("b5_roundtrip_echo_item", {"tools": [tool_resp], "input": [{"role": "user", "content": WQ}, fc,
        {"type": "function_call_output", "call_id": fc.get("call_id"), "output": out}]}, lambda d, t: bool(t) and "13" in t)
else:
    print("no function_call from b1; skipping roundtrip")

with open(os.path.join(OUT, "capability_raw.jsonl"), "w") as f:
    for r in rows:
        f.write(json.dumps(r) + "\n")
print("calls", len(rows), "cost", sum(r["cost"] for r in rows))
