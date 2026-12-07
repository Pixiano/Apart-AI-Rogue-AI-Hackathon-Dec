import os
k, d = os.environ["ADAPTION_API_KEY"], os.path.dirname(os.path.abspath(__file__))
hits = [os.path.join(r, f) for r, _, fs in os.walk(d) for f in fs if k in open(os.path.join(r, f), encoding="utf-8", errors="ignore").read()]
print("key found in:", hits or "none")
