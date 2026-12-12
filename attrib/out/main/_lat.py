import sys, time, os
sys.path.insert(0, 'attrib')
import replay_attrib as ra
d = ra.design('OWN', 'L1', 999)
b = ra.body_of(ra.instr(d), [{"role": "user", "content": ra.task(d)}], "deepseek-v4-flash")
for i in range(3):
    t = time.time(); st, data = ra._api_call(b, retries=0); print(st, round(time.time() - t, 1), flush=True)
