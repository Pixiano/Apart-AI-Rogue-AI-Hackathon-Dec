"""B: Submission/build.py on a COPY (verify/_build/): baseline, unknown citation, odd citation forms, appendix citation, abstract count.
Run: python -I attrib/verify/build_test.py -> attrib/verify/build_test.json"""
import glob, json, os, re, shutil, subprocess, sys
V_DIR = os.path.dirname(os.path.abspath(__file__)); SUB = os.path.join(os.path.dirname(os.path.dirname(V_DIR)), "Submission")
TMP = os.path.join(V_DIR, "_build")


def fresh():
    shutil.rmtree(TMP, ignore_errors=True); os.makedirs(TMP)
    shutil.copy(os.path.join(SUB, "build.py"), TMP)
    for d in ("report/sections", "report/appendix", "report/style", "figures/svg", "refs"):
        shutil.copytree(os.path.join(SUB, d), os.path.join(TMP, d))
    return TMP


def run():
    p = subprocess.run([sys.executable, "-I", "-B", os.path.join(TMP, "build.py")], capture_output=True, text=True, timeout=600)
    return {"rc": p.returncode, "out": p.stdout.strip()[-400:], "err": p.stderr.strip()[-300:]}


def edit(rel, f):
    p = os.path.join(TMP, rel); s = open(p, encoding="utf-8").read(); open(p, "w", encoding="utf-8").write(f(s))


R = {}
fresh(); R["baseline"] = run()
ab = re.search(r'<p id="abstract">(.*?)</p>', "".join(open(f, encoding="utf-8").read() for f in sorted(glob.glob(os.path.join(SUB, "report/sections/*.html")))), re.S)
R["abstract_words_independent"] = len(re.sub(r"<[^>]+>", " ", ab.group(1)).split()) if ab else None
R["abstract_words_independent_html_unescaped"] = None
if ab:
    import html as H
    R["abstract_words_independent_html_unescaped"] = len(H.unescape(re.sub(r"<[^>]+>", " ", ab.group(1))).split())
# raw citation-like tokens left in the source that build.py does not treat as citations
srcs = {f: open(f, encoding="utf-8").read() for f in glob.glob(os.path.join(SUB, "report/**/*.html"), recursive=True)}
R["appendix_raw_cite_tokens"] = {os.path.basename(f): re.findall(r"\{[A-Za-z]+\d{4}[A-Za-z]*\}", s) for f, s in srcs.items() if "appendix" in f and re.findall(r"\{[A-Za-z]+\d{4}[A-Za-z]*\}", s)}
R["sections_brace_tokens_not_cite_pattern"] = {os.path.basename(f): re.findall(r"\{[^{}<>\s]{3,40}\}", re.sub(r"\{[A-Za-z]+\d{4}[A-Za-z]*\}", "", s))[:5] for f, s in srcs.items() if "sections" in f and re.findall(r"\{[^{}<>\s]{3,40}\}", re.sub(r"\{[A-Za-z]+\d{4}[A-Za-z]*\}", "", s))}
fresh(); edit("report/sections/02_1_introduction.html", lambda s: s.replace("</p>", " {Fakeref2099}</p>", 1)); R["unknown_citation_in_body"] = run()
fresh(); edit("report/sections/02_1_introduction.html", lambda s: s.replace("</p>", " {fake_ref-2099} {Fake2099b2}</p>", 1))
edit("report/appendix/E_deviations_from_the_pre_registration.html", lambda s: s.replace("</p>", " {Fakeref2099}</p>", 1))
edit("report/sections/01_abstract.html", lambda s: s.replace('<p id="abstract">', '<p id="abstract">' + "padding " * 300, 1))
R["odd_cites_appendix_cite_and_550_word_abstract"] = run()
html_out = open(os.path.join(TMP, "report/build/supplement.html"), encoding="utf-8").read() if os.path.exists(os.path.join(TMP, "report/build/supplement.html")) else ""
R["appendix_fake_cite_left_raw_in_output"] = "{Fakeref2099}" in html_out
shutil.rmtree(TMP, ignore_errors=True)
json.dump(R, open(os.path.join(V_DIR, "build_test.json"), "w"), indent=1); print(json.dumps(R, indent=1))
