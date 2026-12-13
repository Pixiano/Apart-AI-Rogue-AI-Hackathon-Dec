"""Minimal stdlib client for the Adaption Responses API. Key read from env only, never printed."""
import json, os, time, urllib.request, urllib.error, threading

URL = "https://api.prod.adaptionlabs.ai/api/v1/responses"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
LEDGER = os.environ.get("API_LEDGER") or os.path.join(OUT, "ledger.json")  # per-run ledger avoids the unlocked cross-process race (VERIFY.md)  # persistent call/cost counter across scripts
CAP_CALLS, CAP_USD = 3000, 3.0
RATE = 80  # requests/min
_lock = threading.Lock()
_times = []


class CapHit(Exception):
    pass


def _ledger():
    if os.path.exists(LEDGER):
        with open(LEDGER) as f:
            txt = f.read()
        try:
            return json.JSONDecoder().raw_decode(txt.strip())[0]  # tolerate trailing junk from a torn write
        except ValueError:
            return {"calls": 0, "usd": 0.0}
    return {"calls": 0, "usd": 0.0}


def _save(l):
    os.makedirs(OUT, exist_ok=True)
    with open(LEDGER, "w") as f:
        json.dump(l, f)


def _wait_slot():
    # ponytail: sliding-window limiter, single process only
    with _lock:
        while True:
            now = time.time()
            while _times and now - _times[0] > 60:
                _times.pop(0)
            if len(_times) < RATE:
                _times.append(now)
                return
            time.sleep(60 - (now - _times[0]) + 0.05)


def call(body, retries=3):
    """POST body; returns (status, json_or_error_text). Counts every attempt toward the cap."""
    body = {"store": False, **body}
    for attempt in range(retries + 1):
        with _lock:
            l = _ledger()
            if l["calls"] >= CAP_CALLS or l["usd"] >= CAP_USD:
                raise CapHit(f"cap hit: {l}")
            l["calls"] += 1
            _save(l)
        _wait_slot()
        req = urllib.request.Request(URL, data=json.dumps(body).encode(), method="POST", headers={
            "Authorization": "Bearer " + os.environ["ADAPTION_API_KEY"],
            "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                data = json.loads(r.read().decode())
            cost = float((data.get("usage") or {}).get("cost") or 0)
            with _lock:
                l = _ledger(); l["usd"] += cost; _save(l)
            return 200, data
        except urllib.error.HTTPError as e:
            txt = e.read().decode(errors="replace")[:800]
            if e.code == 429 and attempt < retries:
                time.sleep(60); continue
            if e.code >= 500 and attempt < retries:
                time.sleep(5); continue
            return e.code, txt
        except Exception as e:  # network/timeout
            if attempt < retries:
                time.sleep(5); continue
            return -1, repr(e)[:800]


def text(data):
    if not isinstance(data, dict):
        return None
    if data.get("output_text"):
        return data["output_text"]
    parts = []
    for item in data.get("output") or []:
        for c in item.get("content") or []:
            if isinstance(c, dict) and c.get("text"):
                parts.append(c["text"])
    return "".join(parts) or None


def cost(data):
    return float((data.get("usage") or {}).get("cost") or 0) if isinstance(data, dict) else 0.0
