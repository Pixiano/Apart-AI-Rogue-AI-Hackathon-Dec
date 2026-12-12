import json, sys
d = sys.argv[1]
tr = [json.loads(l) for l in open(d + '/truth.jsonl', encoding='utf-8')]
lg = {json.loads(l)['eid']: json.loads(l) for l in open(d + '/episodes.jsonl', encoding='utf-8')}
for t in tr:
    l = lg[t['eid']]
    print(t['eid'], t['cls'], l['end'], sum(e['t'] == 'call' for e in l['events']), 'steps; flagged', t['flagged'], 'nudge_ev', t['nudge_ev'], t['variant'], 'cost', round(l['cost'], 4))
