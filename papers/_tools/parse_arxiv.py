import sys, json, xml.etree.ElementTree as ET
ns = {'a': 'http://www.w3.org/2005/Atom', 'x': 'http://arxiv.org/schemas/atom'}
r = ET.parse(sys.argv[1]).getroot()
out = {}
for e in r.findall('a:entry', ns):
    i = e.find('a:id', ns).text.split('/abs/')[-1]
    base = i[:i.rfind('v')] if 'v' in i.split('/')[-1] else i
    t = e.find('a:title', ns)
    if t is None:
        out[base] = None
        continue
    g = lambda tag: ' '.join((e.find(tag, ns).text or '').split()) if e.find(tag, ns) is not None else ''
    out[base] = {'title': ' '.join(t.text.split()),
                 'authors': [a.find('a:name', ns).text for a in e.findall('a:author', ns)],
                 'published': e.find('a:published', ns).text[:10],
                 'jref': g('x:journal_ref'), 'comment': g('x:comment')}
json.dump(out, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
for k, v in out.items():
    if not v:
        print(k, '| NOT FOUND'); continue
    a = v['authors']
    print(k, '|', v['published'], '|', v['title'], '|', ', '.join(a[:3]) + (' +%d' % (len(a) - 3) if len(a) > 3 else ''), '|', v['comment'][:70], '|', v['jref'][:50])
