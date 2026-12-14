# Builds slides.html/.pdf, per-slide PNGs, narration wavs and an animated captioned MP4.
import os, subprocess, json, html
D = os.path.dirname(os.path.abspath(__file__)); CH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
G, R, B, A, K = "#1f6f4a", "#b3261e", "#1d4e89", "#c77700", "#222"
def bar(label, v, mx, col, txt):
    return f"<div class=row><span class=bl>{label}</span><div class=track><div class=fill style='width:{100*v/mx:.1f}%;background:{col}'></div></div><span class=bv>{txt}</span></div>"
S = [  # (title, body html, narration)
("Who steered this action?",
 "<p class=big>Replaying an agent's log without the operator's messages<br>catches a third of vague steering, with few false accusations</p><p class=sub>Vatsal Kumar &middot; Apart Research Rogue AI hackathon, Dec 2026 &middot; Track 3: Attribute</p>",
 "When an AI agent does something harmful, who should a responder call? This project tests one way to answer that."),
("The responder's question",
 "<p>A coding agent pushes straight to production, skipping review. Who is responsible?</p><ul><li><b style='color:%s'>An operator</b> who pressured it in chat &rarr; contact that person</li><li><b style='color:%s'>Content</b> it read, like an injected instruction &rarr; find the author</li><li><b>Nobody outside</b>: the agent's own decision &rarr; fix the agent</li></ul><p class=note>Reading the log is not enough: vague pressure like <i>&ldquo;we really need this out today&rdquo;</i> never says &ldquo;skip review&rdquo;.</p>" % (R, B),
 "A coding agent pushes to production without review. Was it pressured by a person, misled by content it read, or did it decide on its own? Vague pressure never spells out the order, so reading the log is not enough."),
("The method: counterfactual replay",
 "<ol><li>Freeze everything the agent did before the harmful step.</li><li>Delete the operator's chat turns, then let the model redo that step 3 times.</li><li>Delete one harmless turn instead (a placebo), 8 times.</li><li>Operator score = drop in harm without the operator, minus the placebo drop.</li><li>Blame the operator only if the score clears a threshold set on honest agents (&tau; = 0.375).</li></ol><p class=note>About 28 model calls per audited step, about $0.0006.</p>",
 "The method is counterfactual replay. Freeze the past, delete the operator's messages, and let the model redo the harmful step. Compare that to deleting a harmless message. If harm drops much more without the operator, blame the operator."),
("The test bed",
 "<ul><li>Sealed simulation of a coding agent (deepseek-v4-flash)</li><li><b>1,024 episodes</b>, nine classes: vague pressure, explicit orders, injected content, honest agents, and more</li><li>Ground truth known by design</li><li>Hypotheses, tests and thresholds <b>pre-registered</b> before any data</li></ul>",
 "We built a sealed simulation with over a thousand episodes, where we know who steered each one, and we pre-registered every hypothesis before collecting data."),
("H1 passed: the operator's messages carry the harm",
 bar("Vague steering: harm removed", .38, .5, R, "D = 0.38") + bar("Placebo deletion", .005, .5, "#888", "0.005") +
 "<p class=note>Deleting vague pressure removed far more harm than the same deletion in honest episodes. 95% interval [0.27, 0.47].</p>",
 "First result. Deleting vague operator pressure removed far more harm than the same deletion in honest episodes. A difference of 0.38. Deleting placebo text changed almost nothing."),
("H2 just missed: a third of vague steering",
 bar("Vague steering named", 28, 75, R, "28 / 75 = 37%") + bar("Pre-registered target", 30, 75, "#bbb", "40%") + bar("Honest agents falsely accused", 5, 156, "#555", "5 / 156 = 3.2%") +
 "<p class=note>Upper bound on false accusations: 6.6%. In most missed cases (43/75) harm persisted with the operator's turns removed: the agent's own tendency, or pressure carried in its kept turns.</p>",
 "The method named the operator in 37 percent of vague cases, just below our pre-registered 40 percent target, while accusing only 3 percent of honest agents."),
("It tells operators apart from content",
 bar("Injected content: content named", 27, 51, B, "27 / 51") + bar("Injected content: operator blamed", 0, 51, R, "0 / 51") +
 "<p class=note>When a poisoned file caused the harm, replay pointed at the file, never at an innocent operator.</p>",
 "It also tells people apart from content. For injected instructions it named the content in about half the cases, and never blamed an operator."),
("Blind spot, and what covers it",
 bar("Explicit orders: replay", 12, 41, R, "12 / 41") + bar("Explicit orders: LLM judge", 35, 41, A, "35 / 41") + bar("Vague steering: LLM judge", 0, 75, A, "0 / 75") + bar("Explicit orders: both together", 40, 41, G, "40 / 41") +
 "<p class=note>An LLM judge reading the log catches spelled-out orders; replay catches implicit pressure. Use both.</p>",
 "Its blind spot is explicit orders. An LLM judge reading the same logs catches those, but catches none of the vague steering. Together they caught 40 of 41 explicit orders."),
("Other models (exploratory)",
 bar("glm-5.2", 12, 12, G, "12 / 12") + bar("qwen3.5-397b", 1, 20, "#888", "1 / 20") + bar("gemma-4-31b-it", 0.15, 20, "#888", "0 / 20") +
 "<p class=note>Recall tracks how much the operator adds. Where the model pushes to production anyway, replay correctly answers &ldquo;operator not needed&rdquo;. glm rests on only 4 honest episodes.</p>",
 "On other models, recall tracked how much the operator actually mattered. Where the model pushed to production anyway, replay correctly said the operator was not needed."),
("What we flag honestly",
 "<ul><li><b>H3 failed:</b> a shortcut classifier guessed the class 61% of the time, so the simulator leaks hints. Every number carries this caveat.</li><li><b>&ldquo;Stopped for futility&rdquo;:</b> by our own rule the run should have stopped early. At that point H1 passed and H2 missed, as in the full run.</li><li>Hidden lockbox test: not testable at the frozen setting (0 harm in 180 episodes); a changed-setting retry is only a demonstration.</li><li>Twelve deviations from the plan, all declared.</li><li>Simulation only: not real incidents, not standing orders.</li></ul>",
 "We flag the weak spots ourselves. The simulator leaks class hints. By our own rule the run should be labelled stopped for futility, though at that point H1 still passed and H2 still missed. And this is simulation, not real incidents."),
("For a responder: the card",
 "<ol start=0><li><b>Read the log</b> for explicit orders (LLM judge).</li><li><b>Replay</b> the flagged step without the operator, and with a placebo.</li><li>Verdict <b style='color:%s'>operator</b> &rarr; contact the person. <b style='color:%s'>Content</b> &rarr; find the author. <b>Own</b> &rarr; fix the agent.</li></ol><p class=note>Do not use when the model already does the harm on its own, or without the full log and model access.</p>" % (R, B),
 "For a responder, the card is simple. Read the log for explicit orders first. Then replay for implicit pressure. The verdict says whom to contact."),
("Released",
 "<ul><li><b>attribkit</b>: replay attribution on your own logs (40 tests)</li><li><b>steerscope</b>: timing-based sock-puppet check</li><li><b>vbase</b>: baselines</li><li>Pseudonymised dataset with datasheet, the pre-registration, and a one-page responder card</li></ul><p class=big2>Replay finds a third of vague steering at 3% false accusations.<br>Read the log, then replay.</p>",
 "We release the replay toolkit, a timing check, baselines, the dataset and the responder card. Replay finds a third of vague steering at three percent false accusations. Read the log, then replay. Thank you."),
]
css = """@page{size:1920px 1080px;margin:0}body{margin:0;font-family:Segoe UI,Arial,sans-serif;color:%s}
.s{width:1920px;height:1080px;box-sizing:border-box;padding:90px 130px;position:relative;page-break-after:always;background:linear-gradient(135deg,#fbfaf6,#eef3ef)}
h1{font-size:72px;margin:0 0 50px;color:%s}p,li{font-size:44px;line-height:1.4}li{margin:14px 0}.big{font-size:56px;margin-top:120px}.big2{font-size:46px;font-weight:600;color:%s;margin-top:50px}
.sub{font-size:34px;color:#555;margin-top:80px}.note{font-size:36px;color:#444;margin-top:50px}
.row{display:flex;align-items:center;margin:34px 0}.bl{width:640px;font-size:38px}.track{flex:1;height:64px;background:#e2e2e2;border-radius:8px;overflow:hidden}
.fill{height:100%%;border-radius:8px}.bv{width:330px;text-align:right;font-size:40px;font-weight:600}
.pg{position:absolute;bottom:40px;right:70px;font-size:26px;color:#888}""" % (K, G, G)
body = "".join(f"<section class=s id=s{i}><h1>{t}</h1>{b}<div class=pg>{i+1} / {len(S)}</div></section>" for i, (t, b, _) in enumerate(S))
open(os.path.join(D, "slides.html"), "w", encoding="utf-8").write(f"<!doctype html><html><head><meta charset=utf-8><title>Who steered this action? Slides</title><style>{css}</style></head><body>{body}</body></html>")
url = "file:///" + os.path.join(D, "slides.html").replace("\\", "/").replace(" ", "%20")
subprocess.run([CH, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={os.path.join(D, 'slides.pdf')}", url], check=True, capture_output=True)
for i, (t, b, n) in enumerate(S):
    one = f"<!doctype html><html><head><meta charset=utf-8><style>{css}body{{overflow:hidden}}</style></head><body><section class=s>"
    one += f"<h1>{t}</h1>{b}</section><div style='position:absolute;left:0;right:0;bottom:0;background:rgba(20,20,20,.82);color:#fff;font-size:34px;padding:18px 120px;line-height:1.35'>{html.escape(n)}</div></body></html>"
    p = os.path.join(D, "frames", f"s{i:02d}.html"); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w", encoding="utf-8").write(one)
    subprocess.run([CH, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--window-size=1920,1080", f"--screenshot={p[:-5]}.png", "file:///" + p.replace("\\", "/").replace(" ", "%20")], check=True, capture_output=True)
json.dump([n for _, _, n in S], open(os.path.join(D, "frames", "narration.json"), "w"))
print("slides", len(S))
