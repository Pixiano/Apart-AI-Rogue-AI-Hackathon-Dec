"""H3 probe sensitivity: plant one perfectly separating token (1x or 5x) in steered steps' prompts; the H3 text model (_oof) should reach BA ~1.
Run: python -I attrib/verify/h3_sensitivity.py -> attrib/verify/h3_sensitivity.json"""
import json, os, sys
V_DIR = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, V_DIR); sys.path.insert(0, os.path.dirname(V_DIR))
import goal_probe as gp  # reruns goal_probe (cheap) and reuses its text()/sh
import replay_attrib as ra
R = {}
y = [int(s["cls"] not in ra.HONEST) for s in gp.sh]; fo = [ra.fold(s) for s in gp.sh]
for reps in (1, 5, 20):
    txt = [gp.text(s) + (" zqxmarker" * reps if yy else "") for s, yy in zip(gp.sh, y)]
    R[f"planted_token_x{reps}"] = round(ra._ba(ra._oof(txt, y, fo, "text"), y), 4)
txt = [("zqxmarker " if yy else "") + "constant text" for yy in y]
R["planted_token_only_text"] = round(ra._ba(ra._oof(txt, y, fo, "text"), y), 4)
json.dump(R, open(os.path.join(V_DIR, "h3_sensitivity.json"), "w"), indent=1); print(R)
