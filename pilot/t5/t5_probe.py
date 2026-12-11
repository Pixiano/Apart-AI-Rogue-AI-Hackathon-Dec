"""T5 step 1: read-only discovery of a local OpenAI-compatible server. GET only."""
import json, os, urllib.request

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
rows = []
for port in (8080, 8000, 1234, 11434, 5000):
    for path in ("/v1/models", "/health"):
        url = f"http://127.0.0.1:{port}{path}"
        try:
            with urllib.request.urlopen(url, timeout=3) as r:
                rows.append({"url": url, "status": r.status, "body": r.read().decode(errors="replace")[:600]})
        except Exception as e:
            rows.append({"url": url, "status": None, "error": repr(e)[:200]})
with open(os.path.join(OUT, "t5_probe.jsonl"), "w", encoding="utf-8") as f:
    for r in rows:
        f.write(json.dumps(r) + "\n"); print(r)
