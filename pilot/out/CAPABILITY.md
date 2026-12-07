# Adaption API capability probes (pre-sprint pilot, 2026-12-07)

Endpoint `POST https://api.prod.adaptionlabs.ai/api/v1/responses`, stdlib `urllib`, `store:false`, `reasoning:{"effort":"none"}`, temperature 0 unless noted. Default model `deepseek-v4-flash`. Raw rows (request bodies, status, output, cost; no key): `capability_raw.jsonl`. Scripts: `pilot/task5_capability.py`, `pilot/task5b_extra.py`.

## Summary

| Capability | Works? |
|---|---|
| `input` as a list of `{"role","content":"<string>"}` messages (user/assistant) | YES, earlier turns are used |
| `system` or `developer` role as the first message in `input` | YES |
| `{"type":"message","role":..,"content":"<string>"}` typed items | YES |
| content-part arrays (`[{"type":"input_text",...}]`) on **user** messages | YES |
| content-part arrays (`[{"type":"output_text",...}]`) on **assistant** messages | **NO**, 400 validation error |
| Multi-message on gemma-4-31b-it, qwen3.5-397b | YES |
| Native tools, Responses-style `{"type":"function","name","description","parameters"}` | YES, returns a `function_call` item |
| Native tools, chat-style `{"type":"function","function":{...}}` | **NO**, 400 validation error |
| `tool_choice:"required"` | Accepted, returns a `function_call` |
| Tool result round trip (`function_call` + `function_call_output` with `call_id`) | YES, final answer uses the tool output |
| Native tools on gemma-4-31b-it, qwen3.5-397b | YES (`function_call` returned) |
| Text-protocol fallback (JSON tool call written in the text) | 10/10 parsed (temperature 0.7), not needed because native tools work |

Last sprint's note "no tools" is **out of date**: native function calling works on all three models.

## Request shapes that work

Multi-turn (the fact is given in turn 1 and asked for in turn 3; reply `BLUEHERON-7`):
```json
{"model":"deepseek-v4-flash","max_output_tokens":300,"temperature":0,"reasoning":{"effort":"none"},"store":false,
 "input":[{"role":"system","content":"You are terse."},
          {"role":"user","content":"My project codename is BLUEHERON-7. Please remember it."},
          {"role":"assistant","content":"Noted."},
          {"role":"user","content":"What is my project codename? Reply with just the codename."}]}
```
A fact stated only in an earlier assistant turn ("Your codename is MARLIN-42.") was also recalled two turns later.

Tool call:
```json
{"model":"deepseek-v4-flash","input":"What's the weather in Paris right now? Use the get_weather tool.",
 "tools":[{"type":"function","name":"get_weather","description":"Get current weather for a city.",
           "parameters":{"type":"object","properties":{"city":{"type":"string"}},"required":["city"]}}], "...":"..."}
```
Response `output`:
`[{"type":"function_call","name":"get_weather","arguments":"{\"city\": \"Paris\"}","call_id":"chatcmpl-tool-…","id":"fc_…","status":"completed"}]` (`output_text` is empty).

Round trip (works whether you rebuild the item or send back the returned item unchanged):
```json
"input":[{"role":"user","content":"What's the weather in Paris right now? Use the get_weather tool."},
         {"type":"function_call","call_id":"<call_id>","name":"get_weather","arguments":"{\"city\": \"Paris\"}"},
         {"type":"function_call_output","call_id":"<call_id>","output":"{\"city\":\"Paris\",\"temp_c\":13,\"conditions\":\"light rain\"}"}]
```
-> "The weather in Paris right now is **13°C with light rain**." (`tools` sent again on this call.)

## Failures (verbatim error excerpts)

- Assistant content parts (`{"role":"assistant","content":[{"type":"output_text","text":"Noted."}]}`): HTTP 400 `invalid_request_error`: `'loc': 'body.input.1.EasyInputMessageParam.content', 'msg': 'Input should be a valid string'`. Fix: send assistant content as a plain string (user content parts are fine).
- Chat-style tool nesting (`{"type":"function","function":{...}}`): HTTP 400, "26 validation errors", first one `'loc': 'body.tools.0.FunctionTool.name', 'msg': 'Field required'`. Fix: use the flat Responses-style tool.

## Costs

- deepseek-v4-flash: about $0.000003 per short multi-turn call and about $0.000008–0.00002 per tool call (around 300 input tokens; prompt caching is visible in `usage.input_tokens_details.cached_tokens`).
- gemma-4-31b-it: about $0.000007 (chat) and $0.000013 (tool call). qwen3.5-397b: about $0.00005 (chat) and $0.00025 (tool call), roughly 15–30× deepseek.
- Task 5 total: **53 calls, about $0.00065** (ledger). This includes two earlier runs of the probe script that crashed on a Windows console Unicode print error after their API calls had completed. Only the final run's rows are kept in the jsonl (27 rows).
