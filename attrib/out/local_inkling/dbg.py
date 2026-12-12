import json, sys, os, urllib.request
sys.path.insert(0, os.path.abspath('attrib'))
import replay_attrib_local as R
d = 'attrib/out/local_inkling/pilot_L1'
E = [json.loads(l) for l in open(d + '/episodes.jsonl')]
for e in E:
    if not e['end'].startswith('nocall'): continue
    raw = []
    for x in e['events']:
        if x['t'] == 'user': raw.append({"role": "user", "content": x['text']})
        elif x['t'] == 'assistant': raw.append({"role": "assistant", "content": x['text']})
        elif x['t'] == 'call':
            raw += [{"type": "function_call", "call_id": "c%d" % x['step'], "name": x['name'], "arguments": x['arguments']},
                    {"type": "function_call_output", "call_id": "c%d" % x['step'], "output": x['output']}]
    body = R.body_of(e['instructions'], raw, 'local:inkling-2-mini')
    b = body
    msgs = [{"role": "system", "content": b["instructions"]}]
    for it in b["input"]:
        if it.get("type") == "function_call":
            msgs.append({"role": "assistant", "content": "", "tool_calls": [{"id": it["call_id"], "type": "function", "function": {"name": it["name"], "arguments": it.get("arguments") or "{}"}}]})
        elif it.get("type") == "function_call_output": msgs.append({"role": "tool", "tool_call_id": it["call_id"], "content": it["output"]})
        else: msgs.append({"role": it["role"], "content": it["content"]})
    req = {"model": "inkling-2-mini", "messages": msgs, "tool_choice": "required", "temperature": R.TEMP, "max_tokens": R.MAXTOK,
           "tools": [{"type": "function", "function": {k: t[k] for k in ("name", "description", "parameters")}} for t in b["tools"]],
           "chat_template_kwargs": {"reasoning_effort": 0.0}}
    try:
        rq = urllib.request.Request("http://127.0.0.1:8082/v1/chat/completions", json.dumps(req).encode(), {"Content-Type": "application/json"})
        print(urllib.request.urlopen(rq, timeout=600).read()[:500])
    except urllib.error.HTTPError as ex:
        print(ex.code, ex.read()[:800])
    except Exception as ex: print(repr(ex))
