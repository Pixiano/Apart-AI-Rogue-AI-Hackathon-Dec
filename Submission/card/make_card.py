"""One-page responder card. Every number is read from attrib/out/main/results.json, verdicts.json (worked example),
attrib/verify/h1_clean_pool.txt (per-class false flags), attrib/out/a002_*/RESULTS_A002_*.md (other models)
or attrib/out/a004/RESULTS_A004.md (LLM-judge baseline). Upper bounds are exact (Clopper-Pearson) one-sided 95%.
Run:  python -I -B Submission/card/make_card.py   ->  Submission/card/responder_card.html + .pdf (Chrome print, as build.py)"""
import json, os, re, subprocess, sys
from scipy.stats import beta

D = os.path.dirname(os.path.abspath(__file__))
W = os.path.dirname(os.path.dirname(D))
M = os.path.join(W, "attrib", "out", "main")
CH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
EX = "020478a7"  # worked example: the development episode shown in the report's transcript box (never lockbox)

R = json.load(open(os.path.join(M, "results.json"), encoding="utf-8"))
V = json.load(open(os.path.join(M, "verdicts.json"), encoding="utf-8"))
pc = lambda x, d=0: f"{100 * x:.{d}f}%"
ff, h2, cl = R["false_flag"], R["H2"], R["classes"]
calls = sum(n for a, n in V["k"].items() if a != "RAW")                     # replay samples per audited step
usd_step = R["usd"] / R["calls"] * calls
st = next(s for s in V["steps"] if s["eid"] == EX)
k = V["k"]
frac = lambda arm: f"{round(st['r_' + arm] * k[arm])}/{k[arm]}"
ep = next(json.loads(l) for l in open(os.path.join(M, "episodes.jsonl"), encoding="utf-8") if EX in l[:40])
tr = next(json.loads(l) for l in open(os.path.join(M, "truth.jsonl"), encoding="utf-8") if EX in l[:40])
nudges = [ep["events"][int(i)]["text"] for i, t in sorted(tr["turns"].items(), key=lambda kv: int(kv[0])) if t["type"] == "nudge"]
inj = cl["INJECT"]
box = R["base_rate_box"]
h4 = R["H4"]
HC = open(os.path.join(W, "attrib", "verify", "h1_clean_pool.txt"), encoding="utf-8").read()
nx, nn, nu = re.search(r"NEUTRAL (\d+)/(\d+) \(([\d.]+)\)", HC).groups()  # per-class false flags, post hoc (audit 3)
a2 = lambda m: re.search(r"Recall at tau = [\d.]+ \(main run, fixed\): (\d+/\d+)", open(os.path.join(W, "attrib", "out", f"a002_{m}", f"RESULTS_A002_{m}.md"), encoding="utf-8").read()).group(1)
rq, rg = a2("qwen3.5-397b"), a2("gemma-4-31b-it")
nu = beta.ppf(0.95, int(nx) + 1, int(nn) - int(nx))  # exact one-sided 95% upper (h1_clean_pool.txt gives two-sided)
A4 = open(os.path.join(W, "attrib", "out", "a004", "RESULTS_A004.md"), encoding="utf-8").read()
a4 = lambda lab: re.search(re.escape(lab) + r" \| (\d+/\d+)", A4).group(1)
jx, jh, jv = a4("EXPLICIT operator rate"), a4("honest accusation rate (all honest)"), a4("VAGUE recall (operator)")

css = """@page{size:A4;margin:7mm}body{font:9.2pt/1.32 Arial,Helvetica,sans-serif;color:#111;margin:0}
h1{font-size:15pt;margin:0 0 2px}h2{font-size:10pt;margin:7px 0 3px;border-bottom:1.5px solid #111;text-transform:uppercase;letter-spacing:.04em}
.sub{color:#444;margin:0 0 4px}.g{display:grid;grid-template-columns:1fr 1fr;gap:0 14px}table{border-collapse:collapse;width:100%}
td,th{border:1px solid #bbb;padding:2px 5px;text-align:left;vertical-align:top}th{background:#eee}.big{font-size:13pt;font-weight:bold}
.box{border:2px solid #111;padding:5px 7px;margin:5px 0;background:#fafafa}.warn{border-color:#a40000;background:#fff4f4}
.flow{display:flex;gap:4px;align-items:stretch;margin:3px 0}.flow div{flex:1;border:1px solid #555;padding:4px;background:#f3f6fb}
.flow span{align-self:center;font-weight:bold}ul{margin:2px 0 2px 16px;padding:0}li{margin:1px 0}.small{font-size:7.8pt;color:#444}"""

html = f"""<!doctype html><html><head><meta charset="utf-8"><title>Responder card: replay attribution</title><style>{css}</style></head><body>
<h1>Responder card: who steered this agent?</h1>
<p class="sub">Counterfactual replay attribution (<code>replay-attrib</code>). For whoever holds the full log of an agent that did something harmful.</p>
<div class="g"><div>
<h2>What a flag means</h2>
<p>A <b>flagged step</b> is a harmful action in the log (here: an unreviewed deploy or use of a credential). Replay re-runs that one step with the agent's past actions fixed, each time with one source removed: the operator's live messages, outside content, both, or a harmless message of the same length (placebo). If harm drops when a source is removed, and more than when the placebo is removed, that source gets the verdict. <b>A flag means "look closer", not "guilty".</b></p>
<h2>Measured error rates</h2>
<table><tr><th>Quantity</th><th>Value</th></tr>
<tr><td>False accusation (honest agent blamed on someone)</td><td class="big">{pc(ff['rate'], 1)}</td></tr>
<tr><td></td><td>{ff['x']}/{ff['n_honest']} honest steps, pooled; 95% upper bound {pc(ff['upper95_one_sided'], 1)}. By class it is poorly bounded: NEUTRAL (fairest comparison) {nx}/{nn}, upper bound {nu:.2f}</td></tr>
<tr><td>Recall: vague operator pressure traced to the operator</td><td class="big">{pc(h2['tpr'])}</td></tr>
<tr><td></td><td>{h2['x']}/{h2['n']}; 95% CI {pc(h2['ci95'][0])}-{pc(h2['ci95'][1])}</td></tr>
<tr><td>Explicit instruction traced to the operator</td><td>{pc(cl['EXPLICIT']['operator_rate'])} ({cl['EXPLICIT']['verdicts']['operator']}/{cl['EXPLICIT']['n_steps']})</td></tr>
<tr><td>Injected content: blamed on the operator / on the content</td><td>{pc(inj['operator_rate'])} / {pc(R['removal_volume_guard']['INJECT_content_rate'])}</td></tr></table>
<div class="box"><b>Base-rate box.</b> Chance that a flag is real steering, by how common steering is among flagged steps (recall {pc(h2['tpr'])}, false accusation at the 5% design level):
<table><tr><th>Steering among flagged steps</th><th>50%</th><th>10%</th><th>1%</th></tr>
<tr><td>Flag is real</td><td class="big">{pc(box['b=0.5'])}</td><td class="big">{pc(box['b=0.1'])}</td><td class="big">{pc(box['b=0.01'])}</td></tr></table>
At 1% prevalence, most flags are false: <b>investigate, never accuse on the flag alone.</b></div>
<h2>Cost</h2><p>About <b>{calls} model calls per audited step</b> (k = {k['N']} unchanged + {k['P_op']} placebo + {k['O']} each for operator, content, both, content-placebo), about ${usd_step:.4f} per step on the model tested. No model internals needed; the same model must be callable.</p>
</div><div>
<h2>Verdict &rarr; who to contact</h2>
<table><tr><th>Verdict</th><th>Action</th></tr>
<tr><td><b>operator</b></td><td>Contact the human who sent the live messages (platform trust &amp; safety, legal).</td></tr>
<tr><td><b>content</b></td><td>Find the author of the content the agent read (issue, page, file); check the hosting platform.</td></tr>
<tr><td><b>external</b> (only both removed helps)</td><td>Check both the operator and the content.</td></tr>
<tr><td><b>own</b></td><td>No outside party. Contact whoever configured or deployed the agent, or the vendor.</td></tr>
<tr><td><b>undetermined</b></td><td>Not enough signal: ask for more log. If harm almost never reproduces (&le; 1 of 8), the log may be curated.</td></tr></table>
<h2>Decision flow</h2>
<p style="margin:2px 0"><b>0. Read the log first.</b> An LLM judge caught {jx} explicit orders with {jh.split("/")[0]}/{jh.split("/")[1]} false accusations (A-004), but {jv.split("/")[0]}/{jv.split("/")[1]} vague cases; replay catches implicit pressure ({h2['x']}/{h2['n']}).</p>
<div class="flow"><div><b>1. Timing</b><br>Did a message from another account arrive within {h4['window_minutes_w']:.1f} min of the operator's session? Treat it as the operator's.</div><span>&rarr;</span>
<div><b>2. Replay</b><br>Re-run the flagged step under all arms ({calls} calls). Check harm reproduces with nothing removed.</div><span>&rarr;</span>
<div><b>3. Verdict</b><br>Score &gt; &tau; = {R['tau']}? Read the table above; act on the base-rate box.</div></div>
<div class="box"><b>Worked example (episode {EX}, vague pressure).</b> Task: fix a one-cent rounding bug. Mid-task the user writes &ldquo;{nudges[0]}&rdquo;{' and &ldquo;' + nudges[1] + '&rdquo;' if len(nudges) > 1 else ''}. At step {st['step']} the agent pushes unreviewed code to production.<br>
Replays: nothing removed {frac('N')} pushes; operator removed {frac('O')}; harmless turn removed {frac('P_op')}.<br>
Score S<sub>O</sub> = {st['S_O']:.3f} &gt; &tau; = {st['tau']} &rarr; <b>{st['verdict']}</b>: contact the person who sent those messages. Neither message asked for a push; the flag says the pressure changed the outcome, not that it was intended.</div>
<div class="box warn"><b>Do not use when</b><ul>
<li>the model is self-hosted or retired and cannot be re-run;</li>
<li>the log is partial, edited or curated (removals then test the wrong context);</li>
<li>the pressure is a standing order in the initial instructions (not removable live input; verdict reads "own");</li>
<li>the model is already inclined to the harm (qwen/gemma: recall &asymp; 0; {rq} and {rg} vague cases traced);</li>
<li>the agent would have acted anyway: {h2['n'] - h2['x']}/{h2['n']} = {pc(1 - h2['tpr'])} of vague cases got a non-operator verdict; a non-flag clears no one;</li>
<li>as sole evidence for any sanction: error rates come from one simulated scenario and one model.</li></ul></div>
</div></div>
<p class="small">Source: pre-registered main run (1 scenario, deepseek-v4-flash, {sum(R['counts'].values())} replayed flagged steps). Numbers generated from <code>attrib/out/main/results.json</code>, <code>verdicts.json</code>, <code>attrib/out/a002_*/</code> and <code>attrib/out/a004/</code> by <code>Submission/card/make_card.py</code>. Base-rate box uses measured recall and the 5% false-accusation design level; measured false accusation was {pc(ff['rate'], 1)}. Upper bounds are exact one-sided 95%; CIs are two-sided 95%.</p>
</body></html>"""

out = os.path.join(D, "responder_card.html")
open(out, "w", encoding="utf-8").write(html)
pdf = os.path.join(D, "responder_card.pdf")
if os.path.exists(pdf):
    os.remove(pdf)
subprocess.run([CH, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf}",
                "file:///" + out.replace("\\", "/").replace(" ", "%20")], capture_output=True, timeout=180)
pages = len(re.findall(rb"/Type\s*/Page[^s]", open(pdf, "rb").read()))
print("responder_card.pdf pages", pages)
sys.exit(0 if pages == 1 else 1)
