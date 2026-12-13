"""Report gate, run after build.py:   python -I -B Submission/build.py && python -I -B Submission/check_report.py
Fails (exit 1) on: main text (everything before References) > 8 pages; abstract outside 150-250 words; a figure
without a "Figure N." caption or never referenced outside its caption; GUIDE/TODO left in sections; a decimal number in
sections/*.html that matches no value in results.json / verdicts.json (as is or x100 for percents) and is not in
numbers_allowlist.txt."""
import glob, html, json, os, re, subprocess, sys

sys.stdout.reconfigure(encoding="utf-8")
D = os.path.dirname(os.path.abspath(__file__))
W = os.path.dirname(D)
CH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
SEC = sorted(glob.glob(os.path.join(D, "report", "sections", "*.html")))
BUILD = os.path.join(D, "report", "build")
fails = []
text = lambda s: html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<!--.*?-->", " ", s, flags=re.S)))

# 0. build is current
rep = os.path.join(BUILD, "report.html")
if not os.path.exists(rep) or max(map(os.path.getmtime, SEC)) > os.path.getmtime(rep):
    sys.exit("FAIL report/build/report.html missing or older than sections: run build.py first")

# 1. main-text pages: print the built report cut before the References heading
full = open(rep, encoding="utf-8").read()
cut = re.search(r"<h2>\s*References", full)
main_html = os.path.join(BUILD, "_main_only.html")
open(main_html, "w", encoding="utf-8").write(full[:cut.start()] + "</body></html>" if cut else full)
pdf = main_html[:-5] + ".pdf"
subprocess.run([CH, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf}",
                "file:///" + main_html.replace("\\", "/").replace(" ", "%20")], capture_output=True, timeout=180)
pages = len(re.findall(rb"/Type\s*/Page[^s]", open(pdf, "rb").read()))
print(f"main text pages (before References): {pages}")
if pages > 8:
    fails.append(f"main text {pages} pages > 8")

# 2. abstract length
ab = re.search(r'<p id="abstract">(.*?)</p>', open(SEC[[os.path.basename(f) for f in SEC].index("01_abstract.html")], encoding="utf-8").read(), re.S)
n = len(text(ab.group(1)).split()) if ab else 0
print(f"abstract words: {n}")
if not 150 <= n <= 250:
    fails.append(f"abstract {n} words, outside 150-250")

# 3. figures: caption present and referenced outside the caption
body = "".join(open(f, encoding="utf-8").read() for f in SEC)
figs = re.findall(r"<figure.*?</figure>", body, re.S)
outside = text(re.sub(r"<figure.*?</figure>", " ", body, flags=re.S))
for i, fg in enumerate(figs, 1):
    cap = re.search(r"<figcaption>\s*(?:<b>)?\s*Figure\s+(\d+)\.", fg)
    if not cap:
        fails.append(f"figure #{i} has no 'Figure N.' caption")
        continue
    if not re.search(rf"\b(?:Figure|Fig\.)\s*{cap.group(1)}\b", outside):
        fails.append(f"Figure {cap.group(1)} is never referenced in the text")
print(f"figures: {len(figs)}")

# 4. leftovers
for f in SEC:
    for m in re.finditer(r"GUIDE|TODO", open(f, encoding="utf-8").read()):
        fails.append(f"{os.path.basename(f)}: '{m.group(0)}' left in")

# 5. number-to-source map (signs ignored: the regex reads "-0.012" as 0.012)
# ponytail: any-value match over ~9k leaves can pass a wrong number by coincidence; key-path pins if that bites
vals = []
def walk(x):
    if isinstance(x, bool) or x is None:
        return
    if isinstance(x, (int, float)):
        vals.append(float(x))
    elif isinstance(x, dict):
        [walk(v) for v in x.values()]
    elif isinstance(x, list):
        [walk(v) for v in x]
for p in ("results.json", "verdicts.json"):
    walk(json.load(open(os.path.join(W, "attrib", "out", "main", p), encoding="utf-8")))
vals = sorted(set(vals))
allow = {l.split("#")[0].strip() for l in open(os.path.join(D, "numbers_allowlist.txt"), encoding="utf-8")} - {""}


def sourced(s):
    d, x = len(s.split(".")[1]), float(s)
    return any(abs(round(abs(v) * m, d) - x) < 1e-9 for v in vals for m in (1, 100))


miss = []
for f in SEC:
    for i, line in enumerate(open(f, encoding="utf-8"), 1):
        for s in re.findall(r"(?<![\w.])(\d+\.\d+)(?![\w.]*\w)", text(line)):
            if s not in allow and not sourced(s):
                miss.append(f"{os.path.basename(f)}:{i}: {s}")
for m in miss:
    print("NO SOURCE", m)
fails += [f"{len(miss)} decimal numbers without a source"] if miss else []

for x in fails:
    print("FAIL", x)
print("check_report:", "FAIL" if fails else "PASS")
sys.exit(1 if fails else 0)
