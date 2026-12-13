"""Before scoring: is the analysis script the one frozen at the pre-registration tag?
Usage:  python -I -B templates/check_prereg_hash.py SCRIPT [--tag prereg-v1] [--record prereg/ANALYSIS_HASH.txt]
Expected hash = the line for SCRIPT in RECORD as it was committed at TAG ("<sha256>  <path>", like LOCKBOX_HASH.txt);
without --record, the sha256 of SCRIPT's own content at TAG. Actual = sha256 of SCRIPT in the working tree.
CRLF is normalised to LF on both sides (git may convert line endings on checkout). Exit 0 match, 1 mismatch, 2 nothing frozen."""
import argparse, hashlib, re, subprocess, sys

ap = argparse.ArgumentParser()
ap.add_argument("script")
ap.add_argument("--tag", default="prereg-v1")
ap.add_argument("--record")
a = ap.parse_args()
path = a.script.replace("\\", "/")
sha = lambda b: hashlib.sha256(b.replace(b"\r\n", b"\n")).hexdigest()
at_tag = lambda p: subprocess.run(["git", "show", f"{a.tag}:{p}"], capture_output=True)

if a.record:
    r = at_tag(a.record.replace("\\", "/"))
    lines = r.stdout.decode("utf-8", "replace").splitlines() if r.returncode == 0 else []
    m = [h for l in lines if path in l for h in re.findall(r"\b[0-9a-f]{64}\b", l)]  # any line naming the file and a sha256
    expected, where = (m[0], f"{a.record}@{a.tag}") if m else (None, None)
else:
    r = at_tag(path)
    expected, where = (sha(r.stdout), f"{path}@{a.tag}") if r.returncode == 0 else (None, None)

actual = sha(open(a.script, "rb").read())
print(f"actual   {actual}  {path} (working tree)")
if expected is None:
    print(f"NOTHING FROZEN: no hash for {path} at tag {a.tag}" + (f" in {a.record}" if a.record else " (file absent at the tag)"))
    sys.exit(2)
print(f"expected {expected}  {where}")
print("MATCH" if actual == expected else "MISMATCH: the analysis code changed after the tag; log a deviation before scoring")
sys.exit(0 if actual == expected else 1)
