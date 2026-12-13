"""Provider-agnostic stdlib client. Requests are Responses-API bodies (model, instructions, input, tools, ...).

Providers:
  adaption  POST {base}/responses (default https://api.prod.adaptionlabs.ai/api/v1), key from env ADAPTION_API_KEY.
  openai    any OpenAI-compatible chat endpoint, POST {base}/chat/completions; body is mapped Responses -> chat and back.
            Model "local:<name>" = llama-server at http://127.0.0.1:8082/v1 with chat_template_kwargs {"reasoning_effort": 0.0}
            (Inkling template: 0.0 = no thinking).
Rate limiter: evenly spaced requests (rate per minute, per process). 429 / 5xx / network errors: exponential backoff
(Retry-After honoured), a 429 pauses every thread of the client. Disk cache keyed by sha256(body, tag, index): reruns cost zero.
Ledger: {"calls", "usd"} JSON, updated under a cross-process file lock and written atomically (temp file + os.replace).
The API key is read from the environment at call time and is never logged, cached or written.
"""
import contextlib, hashlib, json, os, random, threading, time, urllib.error, urllib.request

ADAPTION_URL = "https://api.prod.adaptionlabs.ai/api/v1"
LOCAL_URL = "http://127.0.0.1:8082/v1"


class CapHit(Exception):
    pass


def sha(x):
    return hashlib.sha256(json.dumps(x, sort_keys=True).encode()).hexdigest()


@contextlib.contextmanager
def file_lock(path, timeout=120):
    """Exclusive cross-process lock on path + '.lock' (msvcrt on Windows, fcntl elsewhere)."""
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    f = open(path + ".lock", "a+b")
    t0 = time.time()
    try:
        while True:
            try:
                if os.name == "nt":
                    import msvcrt
                    f.seek(0); msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)
                else:
                    import fcntl
                    fcntl.flock(f.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except OSError:
                if time.time() - t0 > timeout: raise TimeoutError(f"lock busy: {path}.lock")
                time.sleep(0.01 + random.random() * 0.02)
        yield
    finally:
        try:
            if os.name == "nt":
                import msvcrt
                f.seek(0); msvcrt.locking(f.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                import fcntl
                fcntl.flock(f.fileno(), fcntl.LOCK_UN)
        except OSError:
            pass
        f.close()


def atomic_write_json(path, obj):
    tmp = f"{path}.{os.getpid()}.{threading.get_ident()}.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f); f.flush(); os.fsync(f.fileno())
    for a in range(50):  # Windows: a reader may hold the target open for a moment
        try:
            os.replace(tmp, path); return
        except PermissionError:
            time.sleep(0.02 * (a + 1))
    os.replace(tmp, path)


class Ledger:
    def __init__(s, path, cap_calls=None, cap_usd=None):
        s.path, s.cap_calls, s.cap_usd = path, cap_calls, cap_usd

    def read(s):
        try:
            with open(s.path, encoding="utf-8") as f: return json.load(f)
        except FileNotFoundError:
            return {"calls": 0, "usd": 0.0}

    def add(s, calls=0, usd=0.0, check=False):
        """Atomically add to the ledger; with check=True raise CapHit (and add nothing) if a cap is reached."""
        if not s.path: return None
        with file_lock(s.path):
            l = s.read()
            if check and ((s.cap_calls is not None and l["calls"] >= s.cap_calls) or (s.cap_usd is not None and l["usd"] >= s.cap_usd)):
                raise CapHit(f"cap hit: {l}")
            l["calls"] += calls; l["usd"] += usd
            atomic_write_json(s.path, l)
            return l


def to_chat(b, model, chat_kwargs=None):
    """Responses-format body -> OpenAI chat request (ported from replay_attrib.local)."""
    msgs = [{"role": "system", "content": b["instructions"]}] if b.get("instructions") else []
    for it in b["input"]:
        if it.get("type") == "function_call":
            msgs.append({"role": "assistant", "content": "", "tool_calls": [{"id": it["call_id"], "type": "function",
                         "function": {"name": it["name"], "arguments": it.get("arguments") or "{}"}}]})
        elif it.get("type") == "function_call_output": msgs.append({"role": "tool", "tool_call_id": it["call_id"], "content": it["output"]})
        else: msgs.append({"role": it["role"], "content": it["content"]})
    req = {"model": model, "messages": msgs, "temperature": b.get("temperature"), "max_tokens": b.get("max_output_tokens")}
    if b.get("tools"):
        req["tools"] = [{"type": "function", "function": {k: t[k] for k in ("name", "description", "parameters") if k in t}} for t in b["tools"]]
        req["tool_choice"] = b.get("tool_choice", "auto")
    if chat_kwargs: req["chat_template_kwargs"] = chat_kwargs
    return {k: v for k, v in req.items() if v is not None}


def from_chat(data):
    m = data["choices"][0]["message"]
    out = [{"type": "message", "content": [{"type": "output_text", "text": m["content"]}]}] if m.get("content") else []
    return {"output": out + [{"type": "function_call", "call_id": tc.get("id") or f"lc_{n}", "name": tc["function"]["name"],
                              "arguments": tc["function"].get("arguments") or "{}"} for n, tc in enumerate(m.get("tool_calls") or [])],
            "usage": data.get("usage") or {}}


def text(data):
    if not isinstance(data, dict): return None
    if data.get("output_text"): return data["output_text"]
    return "".join(c["text"] for it in data.get("output") or [] for c in it.get("content") or [] if isinstance(c, dict) and c.get("text")) or None


def cost(data):
    return float((data.get("usage") or {}).get("cost") or 0) if isinstance(data, dict) else 0.0


class Client:
    def __init__(s, provider="adaption", base_url=None, key_env=None, rate=60, cache_dir=None, ledger=None,
                 cap_calls=None, cap_usd=None, retries=6, backoff=2.0, max_backoff=120.0, timeout=600, chat_kwargs=None, transport=None):
        s.provider, s.base_url = provider, base_url
        s.key_env = key_env or ("ADAPTION_API_KEY" if provider == "adaption" else "OPENAI_API_KEY")
        s.rate, s.cache_dir, s.retries, s.backoff, s.max_backoff, s.timeout = rate, cache_dir, retries, backoff, max_backoff, timeout
        s.chat_kwargs, s.ledger = chat_kwargs, Ledger(ledger, cap_calls, cap_usd)
        s.transport = transport or s._post  # tests inject a fake (url, payload, headers) -> (status, json|text, headers)
        s._lock, s._next, s._pause = threading.Lock(), 0.0, 0.0
        s.stats = {"calls": 0, "cached": 0, "errors": 0, "usd": 0.0, "latency_s": 0.0}

    def _route(s, body):
        m = body["model"]
        if m.startswith("local:"):
            return f"{(s.base_url or LOCAL_URL).rstrip('/')}/chat/completions", to_chat(body, m[6:], s.chat_kwargs or {"reasoning_effort": 0.0}), True
        if s.provider == "openai":
            return f"{(s.base_url or LOCAL_URL).rstrip('/')}/chat/completions", to_chat(body, m, s.chat_kwargs), True
        return f"{(s.base_url or ADAPTION_URL).rstrip('/')}/responses", {"store": False, **body}, False

    def _post(s, url, payload, headers):
        rq = urllib.request.Request(url, json.dumps(payload).encode(), headers, method="POST")
        try:
            with urllib.request.urlopen(rq, timeout=s.timeout) as r: return r.status, json.loads(r.read().decode()), dict(r.headers)
        except urllib.error.HTTPError as e:
            return e.code, e.read().decode(errors="replace")[:800], dict(e.headers or {})
        except Exception as e:  # network / timeout; repr never contains the key (headers are not in exceptions)
            return -1, type(e).__name__ + ": " + str(e)[:300], {}

    def _wait(s):
        with s._lock:
            t = max(time.time(), s._next, s._pause); s._next = t + 60.0 / s.rate
        time.sleep(max(0.0, t - time.time()))

    def call(s, body):
        """One request with retries. -> (status, data). Every attempt counts toward the ledger cap."""
        url, payload, chat = s._route(body)
        key = os.environ.get(s.key_env)
        headers = {"Content-Type": "application/json", **({"Authorization": "Bearer " + key} if key else {})}
        if s.provider == "adaption" and not chat and not key: return -2, f"missing env {s.key_env}"
        st, data = -1, None
        for a in range(s.retries + 1):
            s.ledger.add(calls=1, check=True)
            s._wait(); t0 = time.time()
            st, data, hdr = s.transport(url, payload, headers)
            s.stats["calls"] += 1; s.stats["latency_s"] += time.time() - t0
            if st == 200:
                if chat: data = from_chat(data)
                c = cost(data); s.stats["usd"] += c
                if c: s.ledger.add(usd=c)
                return 200, data
            s.stats["errors"] += 1
            if a == s.retries or not (st == 429 or st == -1 or (isinstance(st, int) and st >= 500)): break
            ra = {k.lower(): v for k, v in (hdr or {}).items()}.get("retry-after")
            wait = float(ra) if ra and str(ra).replace(".", "", 1).isdigit() else min(s.max_backoff, s.backoff * 2 ** a) * (0.5 + random.random() / 2)
            if st == 429:
                with s._lock: s._pause = max(s._pause, time.time() + wait)  # pause every thread of this client
            time.sleep(wait)
        return st, data

    def fetch(s, body, tag, i):
        """Disk-cached call (same key scheme as attrib/replay_attrib.py). -> (status, data, cached)."""
        key = sha({"b": body, "t": tag, "i": i})
        p = os.path.join(s.cache_dir, key[:2], key + ".json") if s.cache_dir else None
        if p and os.path.exists(p):
            s.stats["cached"] += 1
            with open(p, encoding="utf-8") as f: return 200, json.load(f), True
        st, data = s.call(body)
        if st == 200 and p:
            os.makedirs(os.path.dirname(p), exist_ok=True); atomic_write_json(p, data)
        return st, data, False

    def sample(s, body, tag, i):
        """One replay sample; one retry with a new index (i + 1000) if the reply is empty. Plain text without a call is valid.
        -> (function_calls, status, cost, cached, output_items); status 'empty' if both tries were empty."""
        c, hit, out = 0.0, True, []
        for ii in (i, i + 1000):
            st, data, h = s.fetch(body, tag, ii); hit = hit and h
            if st != 200: return [], st, c, hit, []
            c += 0 if h else cost(data); out = data.get("output") or []
            fcs = [x for x in out if x.get("type") == "function_call"]
            if fcs or text(data): return fcs, 200, c, hit, out
        return [], "empty", c, hit, out

    def summary(s):
        st = dict(s.stats); n = max(1, st["calls"])
        st["mean_latency_s"] = st["latency_s"] / n; return st
