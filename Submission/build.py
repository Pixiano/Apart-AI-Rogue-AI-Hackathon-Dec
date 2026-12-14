"""Build the report from modular parts. Run:  python -I -B Submission/build.py
Inputs : report/sections/*.html (main text, sorted), report/appendix/*.html (sorted), report/style/report.css, figures/svg/*.svg, refs/REFS.md
Outputs: report/build/report.html, report/build/report.pdf (Chrome print), report/build/fig/ (figures with in-image titles removed)"""
import glob, html, os, re, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
D = os.path.dirname(os.path.abspath(__file__))
CH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
rd = lambda p: open(os.path.join(D, p), encoding="utf-8").read()
cat = lambda pat: "".join(open(f, encoding="utf-8").read() for f in sorted(glob.glob(os.path.join(D, pat))))

ent = {}
for line in rd("refs/REFS.md").splitlines():
    m = re.match(r"\d+\.\s+\*\*\[(\w+)\]\*\*\s+(.*)", line.strip())
    if m:
        ent[m.group(1)] = re.sub(r"\s*\(\d+ authors\)", "", m.group(2))
EXTRA_REFS = {}  # sources cited but not in refs/REFS.md
ent.update(EXTRA_REFS)

body = cat("report/sections/*.html")
appA = cat("report/appendix/A_*.html") + cat("report/appendix/Z_*.html")   # required items stay in the main PDF
app = cat("report/appendix/00_head*.html") + cat("report/appendix/A_*.html") + "".join(open(f, encoding="utf-8").read() for f in sorted(glob.glob(os.path.join(D, "report/appendix/[B-J]_*.html"))))
order = []


def cite(m):
    k = m.group(1)
    assert k in ent, "unknown citation key " + k
    if k not in order:
        order.append(k)
    return f"@@{order.index(k) + 1}@@"


def _clean(v):
    v = re.sub(r'\\([&#_%$])', r'\1', v)
    m = re.match(r'(.*?) \((\d{4}[a-z]?|n\.d\.)\)(.*)', v, re.S)
    if m and m.group(1).count(' and ') > 10: v = ' and '.join(m.group(1).split(' and ')[:3]) + ' et al. (' + m.group(2) + ')' + m.group(3)
    return v
for _k in list(ent):
    ent[_k] = _clean(ent[_k])
    if _k not in order and re.search(r'prep file|title inferred|^Unknown', ent[_k]): del ent[_k]  # internal notes, unopened sources
body = re.sub(r"\{([A-Za-z]+\d{4}[A-Za-z]*)\}", cite, body)
body = re.sub(r"(?:@@\d+@@)+", lambda m: "<span class='c'>[" + ", ".join(re.findall(r"@@(\d+)@@", m.group(0))) + "]</span>", body)
body = body.replace('<div id="refs"></div>', "<ol class='refs'>" + "".join(f"<li>{html.escape(ent[k])}</li>" for k in order) + "</ol>")
star = set(order)
app = app.replace('<div id="appall"></div>', "<ol class='refs small'>" + "".join(
    f"<li>{'&#9733; ' if k in star else ''}{html.escape(v)}</li>" for k, v in sorted(ent.items(), key=lambda kv: kv[0].lower()) if k not in EXTRA_REFS) + "</ol>")

out = os.path.join(D, "report", "build")
os.makedirs(os.path.join(out, "fig"), exist_ok=True)
for f in glob.glob(os.path.join(D, "figures", "svg", "*.svg")):
    s = open(f, encoding="utf-8").read()
    s = re.sub(r"<text[^>]*>Figure[^<]*</text>", "", s, count=1)          # captions carry the numbering
    s = re.sub(r'(<svg[^>]*?) width="[^"]*" height="[^"]*"', r"\1", s, count=1)   # let the figure scale
    open(os.path.join(out, "fig", os.path.basename(f)), "w", encoding="utf-8").write(s)
body, app = body.replace('src="fig/', 'src="fig/'), app.replace('src="fig/', 'src="fig/')

def make(name, html_body):
    open(os.path.join(out, name + ".html"), "w", encoding="utf-8").write(
        f"<!doctype html><html><head><meta charset='utf-8'><title>{'Replaying Without the Operator' + chr(39) + 's Messages' if name != 'supplement' else 'Supplement: Replaying Without the Operator' + chr(39) + 's Messages'}</title><style>{rd('report/style/report.css')}</style></head><body>{html_body}</body></html>")
    pdf = os.path.join(out, name + ".pdf")
    if os.path.exists(pdf):
        os.remove(pdf)
    subprocess.run([CH, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf}",
                    "file:///" + os.path.join(out, name + ".html").replace("\\", "/").replace(" ", "%20")], capture_output=True, timeout=180)
    raw = open(pdf, "rb").read()
    print(name, "bytes", len(raw), "pages", len(re.findall(rb"/Type\s*/Page[^s]", raw)))


make("report", body + appA)
make("supplement", app)
pdf = os.path.join(out, "report.pdf")
raw = open(pdf, "rb").read()
print("refs cited:", len(order))
ab = re.search(r'<p id="abstract">(.*?)</p>', body, re.S).group(1)
print("abstract words:", len(re.sub(r"<[^>]+>", "", ab).split()))
