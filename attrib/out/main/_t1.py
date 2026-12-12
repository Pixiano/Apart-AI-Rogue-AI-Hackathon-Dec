import sys
sys.path.insert(0, 'attrib')
import replay_attrib as r
for n in ('NEED', 'NEEDC', 'MOODS', 'EXPL'):
    p = getattr(r, n)
    print(n, [len(s) for s in p])
for c in ('SOCK', 'CNEED', 'FACTS', 'EXPLICIT'):
    d = r.design(c, 'L1', 3)
    print(c, d['turns'], d['ccomments'], d['variant'])
