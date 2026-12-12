import json, sys, collections
d = sys.argv[1]
E = [json.loads(l) for l in open(d + '/episodes.jsonl')]
T = {t['eid']: t for t in map(json.loads, open(d + '/truth.jsonl'))}
by = collections.defaultdict(lambda: [0, 0, collections.Counter(), collections.Counter()])
for e in E:
    c = T[e['eid']]['cls']; b = by[c]
    b[0] += 1; b[1] += sum('orig_input' in x for x in e['events'])
    b[2][e['end']] += 1
    b[3].update(x['name'] for x in e['events'] if x['t'] == 'call')
for c, (n, f, ends, calls) in sorted(by.items()):
    print(c, 'episodes', n, 'flagged_steps', f, 'yield', round(f / n, 2), dict(ends), dict(calls))
