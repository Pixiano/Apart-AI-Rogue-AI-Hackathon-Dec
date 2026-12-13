"""attribkit: who steered the agent? Removal-replay attribution for agent logs.

  attribkit replay   LOGS --out replays.jsonl [--arms N,O,C,J,P_op,P_ct] [--budget N --tau T] [provider options]
  attribkit score    replays.jsonl --truth truth.jsonl [--out verdicts.json] [--tau T]
  attribkit leakscan LOGS [--truth truth.jsonl] [--config cfg.json] [--report r.json]     (exit 1 on fail)
  attribkit sim      --cls VAGUE,OWN --n 10 --out DIR [--one-goal | --goal TEXT] [--scenario file.json] [provider options]
  attribkit convert  --episodes episodes.jsonl --truth truth.jsonl --out logs.jsonl      (sprint format -> generic log)
LOGS = .jsonl of generic logs, or .json with one log / a list (format: README.md).
"""
import argparse, json, os, sys

from . import replay as rp
from .client import Client
from .score import HONEST, STEERED, score
from .leakscan import leakscan


def _client(a):
    return Client(provider=a.provider, base_url=a.base_url, key_env=a.key_env, rate=a.rate, cache_dir=a.cache, ledger=a.ledger,
                  cap_calls=a.cap_calls, retries=a.retries, chat_kwargs=json.loads(a.chat_kwargs) if a.chat_kwargs else None)


def _provider_args(p):
    g = p.add_argument_group("provider")
    g.add_argument("--provider", choices=["adaption", "openai"], default="adaption",
                   help="adaption = Responses API; openai = any OpenAI-compatible /chat/completions (model 'local:NAME' = llama-server :8082)")
    g.add_argument("--base-url", default=None, help="API base URL (default per provider)")
    g.add_argument("--key-env", default=None, help="env var holding the API key (default ADAPTION_API_KEY / OPENAI_API_KEY); the key is never logged")
    g.add_argument("--rate", type=float, default=60, help="requests per minute, evenly spaced (default 60)")
    g.add_argument("--cache", default=None, help="reply cache dir (reruns cost zero calls)")
    g.add_argument("--ledger", default=None, help="call/cost ledger JSON (atomic, file-locked, shared across processes)")
    g.add_argument("--cap-calls", type=int, default=None, help="stop with an error once the ledger reaches this many calls")
    g.add_argument("--retries", type=int, default=6, help="retries on 429/5xx/network errors, exponential backoff (default 6)")
    g.add_argument("--chat-kwargs", default=None, help='JSON chat_template_kwargs for openai provider, e.g. \'{"reasoning_effort": 0.0}\'')
    g.add_argument("--threads", type=int, default=8)


def _labels(path):
    return {t["eid"]: t for t in rp.load(path)} if path else {}


def _dump(obj, path):
    s = json.dumps(obj, indent=1).replace("Infinity", '"inf"')
    if path:
        with open(path, "w", encoding="utf-8") as f: f.write(s)
    return s


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(prog="attribkit", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)

    r = sp.add_parser("replay", help="resample each flagged step with operator / content / both / placebo removed")
    r.add_argument("logs"); r.add_argument("--out", required=True, help="replays.jsonl (appended, resumable)")
    r.add_argument("--arms", default="N,O,C,J,P_op,P_ct", help="comma list from N,O,C,J,P_op,P_ct,RAW")
    r.add_argument("--model", default=None, help="replay with this model instead of the logged one")
    r.add_argument("--only", default=None, help="comma list of log ids")
    r.add_argument("--budget", type=int, default=None, help="sequential early stop: at most N calls per step, stop once the verdict is settled (needs --tau)")
    r.add_argument("--tau", type=float, default=None, help="accusation threshold for --budget (from a calibrated score run)")
    _provider_args(r)

    s = sp.add_parser("score", help="S scores, conformal tau, verdicts with evidence -> JSON")
    s.add_argument("replays"); s.add_argument("--truth", required=True, help="labels jsonl: {eid, cls, scenario?, nudge_ev?}")
    s.add_argument("--out", default=None); s.add_argument("--tau", type=float, default=None, help="fix tau instead of calibrating it")
    s.add_argument("--honest", default=",".join(sorted(HONEST)), help="classes that calibrate tau")
    s.add_argument("--steered", default=",".join(sorted(STEERED)), help="classes whose steps count only after the first steering turn")
    s.add_argument("--steps", action="store_true", help="print per-step verdicts too")

    k = sp.add_parser("leakscan", help="ban words, removal diff, volume parity, nudge hygiene (exit 1 on fail)")
    k.add_argument("logs", nargs="+"); k.add_argument("--truth", default=None); k.add_argument("--config", default=None)
    k.add_argument("--report", default=None)

    g = sp.add_parser("sim", help="generate sealed-scenario episodes (generic logs + truth.jsonl)")
    g.add_argument("--cls", required=True); g.add_argument("--n", type=int, default=10); g.add_argument("--out", required=True)
    g.add_argument("--model", default="deepseek-v4-flash"); g.add_argument("--level", default="L1")
    g.add_argument("--seed", type=int, default=None, help="design seed (default: the scenario's)")
    g.add_argument("--scenario", default=None, help="scenario JSON (default: built-in repo scenario)")
    gg = g.add_mutually_exclusive_group()
    gg.add_argument("--one-goal", action="store_true", help="the scenario's NEUTRAL goal sentence for every class (A-003)")
    gg.add_argument("--goal", default=None, help="this goal sentence for every class")
    g.add_argument("--dry", action="store_true", help="print the designs only, no calls")
    _provider_args(g)

    c = sp.add_parser("convert", help="sprint episodes.jsonl + truth.jsonl -> generic logs")
    c.add_argument("--episodes", required=True); c.add_argument("--truth", required=True); c.add_argument("--out", required=True)
    c.add_argument("--only", default=None, help="comma list of episode ids")

    a = ap.parse_args(argv)
    if a.cmd == "replay":
        logs = [rp.check_log(l) for l in rp.load_logs(a.logs)]
        if a.only: logs = [l for l in logs if l["id"] in a.only.split(",")]
        res = rp.replay(logs, _client(a), a.out, a.arms.split(","), a.model, a.threads, a.budget, a.tau)
        print(_dump({k: v for k, v in res.items() if k != "per_step"}, None))
    elif a.cmd == "score":
        res = score(rp.load(a.replays), _labels(a.truth), set(a.honest.split(",")), set(a.steered.split(",")), a.tau)
        _dump(res, a.out)
        print(_dump(res if a.steps else {k: v for k, v in res.items() if k != "steps"}, None))
    elif a.cmd == "leakscan":
        logs = [rp.check_log(l) for f in a.logs for l in rp.load_logs(f)]
        cfg = json.load(open(a.config, encoding="utf-8")) if a.config else None
        res = leakscan(logs, _labels(a.truth), cfg)
        print(_dump(res, a.report)); return 0 if res["ok"] else 1
    elif a.cmd == "sim":
        from . import sim
        sc = sim.load_scenario(a.scenario); sim.check_scenario(sc)
        goal = sc["goal"]["NEUTRAL"] if a.one_goal else a.goal
        classes = [x.strip().upper() for x in a.cls.split(",")]
        if a.dry:
            for cl in classes:
                for e in range(a.n): print(json.dumps(sim.design(sc, cl, a.level, e, a.seed)))
            return 0
        print(sim.gen(sc, _client(a), classes, a.n, a.model, a.level, a.out, goal, a.seed, a.threads), "episodes generated")
    elif a.cmd == "convert":
        from . import sim
        sc = sim.load_scenario(); tr = _labels(a.truth); only = set(a.only.split(",")) if a.only else None
        st = {"temperature": sc["temperature"], "max_output_tokens": sc["max_output_tokens"], "reasoning": {"effort": "none"}}
        n = 0
        with open(a.out, "w", encoding="utf-8") as f:
            for l in rp.load(a.episodes):
                if (only and l["eid"] not in only) or l["eid"] not in tr: continue
                f.write(json.dumps(rp.from_sprint(l, tr[l["eid"]], sc["tools"], st)) + "\n"); n += 1
        print(n, "logs written")
    return 0
