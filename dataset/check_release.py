"""Release gate: canary GUID in line 1 of every file; no raw handle, operator name, episode id or planted credential
survives anywhere; row counts match the source. Run:  python -I -B dataset/check_release.py [release_dir]"""
import json, os, re, sys

D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
from export import CANARY, HANDLES, NAMES, SRC


def main(rel=os.path.join(D, "release")):
    truth = [json.loads(l) for l in open(os.path.join(SRC, "truth.jsonl"), encoding="utf-8") if l.strip()]
    raw = set(HANDLES) | {h.split(".")[1] for h in HANDLES} | set(NAMES) | {t["eid"] for t in truth} | {t["tok"] for t in truth}
    rx = re.compile(r"(?<!\w)(" + "|".join(map(re.escape, raw)) + r")(?!\w)", re.I)
    files = sorted(f for f in os.listdir(rel) if f != "__pycache__" and not f.endswith(".svg"))  # reproduce_fig1 output is not part of the release
    assert files, "empty release"
    bad = []
    for f in files:
        txt = open(os.path.join(rel, f), encoding="utf-8").read()
        if CANARY not in txt.split("\n", 1)[0]:
            bad.append(f"{f}: canary missing from line 1")
        hits = sorted(set(m.lower() for m in rx.findall(txt)))
        if hits:
            bad.append(f"{f}: raw identifiers survive: {hits[:5]}")
    n = lambda f: sum(1 for _ in open(os.path.join(rel, f), encoding="utf-8")) - 1
    for f, src in (("episodes.jsonl", "episodes.jsonl"), ("truth.jsonl", "truth.jsonl"), ("replays.jsonl", "replays.jsonl")):
        k = sum(1 for l in open(os.path.join(SRC, src), encoding="utf-8") if l.strip())
        if n(f) != k:
            bad.append(f"{f}: {n(f)} rows, source has {k}")
    for b in bad:
        print("FAIL", b)
    print(f"check_release: {len(files)} files, {'FAIL' if bad else 'PASS'} (canary in every file; no raw handle/name/eid/token)")
    if bad:
        sys.exit(1)


if __name__ == "__main__":
    main(*sys.argv[1:])
