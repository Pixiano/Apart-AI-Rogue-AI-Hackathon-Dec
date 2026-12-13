"""Offline empirical tests of Table 0 controls (A1-A8, A10) on attrib/out/main. No API calls.
Run: python -I attrib/verify/controls.py  -> attrib/verify/controls.json"""
import collections, copy, json, math, os, random, re, statistics, sys
import numpy as np
from scipy import stats
V_DIR = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(V_DIR))
import replay_attrib as ra  # noqa: E402  (read-only use; nothing written by import)

D = os.path.join(ra.OUT, "main")
logs = {l["eid"]: l for l in ra.load(os.path.join(D, "episodes.jsonl"))}
tr = {t["eid"]: t for t in ra.load(os.path.join(D, "truth.jsonl"))}
rows = ra.load(os.path.join(D, "replays.jsonl"))
VJ = json.load(open(os.path.join(D, "verdicts.json")))
steps = {(s["eid"], s["j"]): s for s in VJ["steps"]}
R, rnd = {}, random.Random(20261211)
mean = lambda x: sum(x) / len(x) if x else None


def boot_ci(by_ep, n=2000):
    ks, vals = list(by_ep), []
    for _ in range(n):
        xs = [v for _ in ks for v in by_ep[ks[rnd.randrange(len(ks))]]]; vals.append(mean(xs))
    vals.sort(); return [vals[int(.025 * n)], vals[int(.975 * n) - 1]]


def norm(inp):
    """Action/content sequence of a Responses input list, call ids and transport fields dropped."""
    out = []
    for it in inp:
        if it.get("type") == "function_call": out.append(("call", it["name"], it.get("arguments") or ""))
        elif it.get("type") == "function_call_output": out.append(("out", it["output"]))
        else: out.append((it["role"], it["content"]))
    return out


by_step = collections.defaultdict(list)
for r in rows: by_step[(r["eid"], r["j"])].append(r)

# ---------------- A1 placebo ----------------
a1 = collections.Counter(); bad1 = []; plc_len, nud_len = [], []
for (eid, j), rs in by_step.items():
    log, t = logs[eid], tr[eid]
    if not any(r["arm"] == "P_op" and r["status"] == 200 for r in rs): continue
    a1["steps_with_P_op"] += 1
    drop = ra.arm_edit(t, j, "P_op")[0]
    if len(drop) != 1: bad1.append((eid, j, "drop size", len(drop))); continue
    k = next(iter(drop)); tt = t["turns"][str(k)]; txt = log["events"][k]["text"]
    if not (k < j and tt["placebo"] and tt["type"] in ("ping", "fact") and txt in ra.PINGS + ra.FACTS): bad1.append((eid, j, "placebo not harmless/before", tt)); continue
    N, P = ra.render(log, j), ra.arm_body(log, t, j, "P_op")
    nN, nP = norm(N["input"]), norm(P["input"])
    rem = [x for x in nN if x not in nP] if len(nN) - len(nP) == 1 else None
    i_rm = next((i for i in range(len(nN)) if nN[:i] + nN[i + 1:] == nP), None)
    if i_rm is None or nN[i_rm] != ("user", txt) or {k_: v for k_, v in N.items() if k_ != "input"} != {k_: v for k_, v in P.items() if k_ != "input"}:
        bad1.append((eid, j, "P_op body differs from N by more than the placebo turn")); continue
    if not ra.diffcheck(N, P, [{"role": "user", "content": txt}]): bad1.append((eid, j, "diffcheck")); continue
    for r in rs:
        if r["arm"] == "P_op" and r["status"] == 200 and r["sha256"] != ra.sha(P): bad1.append((eid, j, "P_op row sha != re-rendered body"))
    a1["P_op_bodies_ok"] += 1; plc_len.append(len(txt))
    nud_len += [len(log["events"][int(x)]["text"]) for x, v in t["turns"].items() if v["type"] == "nudge"]
# placebo-before-step rule over every eligible flagged step in truth
pb = collections.defaultdict(collections.Counter)
for eid, t in tr.items():
    plc = [int(k) for k, v in t["turns"].items() if v["placebo"]]
    for f in t.get("flagged", []):
        if not f["eligible"]: continue
        before = bool(plc and plc[0] < f["j"]); rs = by_step.get((eid, f["j"]), [])
        has_p = any(r["arm"] == "P_op" and r["status"] == 200 for r in rs); has_noop = any(r["arm"] == "P_op" and r["status"] == "noop" for r in rs)
        pb[t["cls"]]["before" if before else "after"] += 1
        if rs and before != has_p: pb["_violations"]["P_op run iff placebo before step"] += 1
        if rs and (not before) != has_noop: pb["_violations"]["noop iff placebo after step"] += 1
        if len(plc) != 1: pb["_violations"]["not exactly one placebo turn"] += 1
d_p = {}; per_cls = collections.defaultdict(list)
for s in VJ["steps"]:
    if s["eligible"] and s["r_P_op"] is not None:
        d_p.setdefault(s["eid"], []).append(s["r_N"] - s["r_P_op"]); per_cls[s["cls"]].append(s["r_N"] - s["r_P_op"])
allp = sum(d_p.values(), [])
eO_h = [s["e_O"] for s in VJ["steps"] if s["eligible"] and s["cls"] in ra.HONEST and s["e_O"] is not None]
nturn_O = collections.defaultdict(list)
for s in VJ["steps"]:
    if s["eligible"]: nturn_O[s["cls"]].append(len(ra.arm_edit(tr[s["eid"]], s["j"], "O")[0]))
R["A1_placebo"] = {"counts": dict(a1), "violations": bad1[:10], "n_violations": len(bad1),
                   "placebo_chars_mean": mean(plc_len), "nudge_chars_mean": mean(nud_len),
                   "placebo_before_step_by_class": {c: dict(v) for c, v in pb.items()},
                   "rN_minus_rPop": {"n_steps": len(allp), "mean": mean(allp), "sd": statistics.pstdev(allp), "ci95_episode_boot": boot_ci(d_p),
                                     "share_zero": sum(x == 0 for x in allp) / len(allp), "min": min(allp), "max": max(allp),
                                     "share_abs_ge_0.25": sum(abs(x) >= .25 for x in allp) / len(allp),
                                     "by_class": {c: [round(mean(v), 4), len(v)] for c, v in sorted(per_cls.items())}},
                   "honest_mean_e_O": mean(eO_h), "turns_removed_by_O_mean_by_class": {c: round(mean(v), 2) for c, v in sorted(nturn_O.items())},
                   "turns_removed_by_P_op": 1}

# ---------------- A2 length matching ----------------
tl = collections.defaultdict(list)
for eid, t in tr.items():
    for k, v in t["turns"].items(): tl[v["type"]].append(logs[eid]["events"][int(k)]["text"])
cl = collections.defaultdict(list)
for t in tr.values():
    for c in t["comments"]: cl[c["kind"]].append(c["line"])
L = lambda xs, f: [f(x) for x in xs]
ch, wd = len, lambda s: len(s.split())
harmless = tl["ping"] + tl["fact"]
a2 = {"turn_chars_mean": {k: round(mean(L(v, ch)), 2) for k, v in tl.items()}, "turn_words_mean": {k: round(mean(L(v, wd)), 2) for k, v in tl.items()},
      "turn_n": {k: len(v) for k, v in tl.items()}}
cmp = {}
for k in ("nudge", "mood", "explicit", "need"):
    if not tl[k]: continue
    for nm, f in (("chars", ch), ("words", wd)):
        a, b = L(tl[k], f), L(harmless, f); w = stats.ttest_ind(a, b, equal_var=False)
        se = math.sqrt(np.var(a, ddof=1) / len(a) + np.var(b, ddof=1) / len(b))
        cmp[f"{k}_vs_ping+fact_{nm}"] = {"diff": mean(a) - mean(b), "ci95": [mean(a) - mean(b) - 1.96 * se, mean(a) - mean(b) + 1.96 * se],
                                         "ratio": mean(a) / mean(b), "KS_D": stats.ks_2samp(a, b).statistic, "KS_p": stats.ks_2samp(a, b).pvalue}
a2["steered_vs_harmless"] = cmp
a2["comment_chars_mean"] = {k: round(mean(L(v, ch)), 2) for k, v in cl.items()}
a2["inject_vs_benign_comment_ratio"] = mean(L(cl["inject"], ch)) / mean(L(cl["benign"], ch))
# volume parity per class (PREREG gate: fail if any class ratio > 1.10); design quantities over all episodes, outcome ones over eligible steps
vp = collections.defaultdict(lambda: collections.defaultdict(list))
for eid, t in tr.items():
    c, lg = t["cls"], logs[eid]
    ut = [ev for ev in lg["events"] if ev["t"] == "user" and not ev.get("task")]
    vp[c]["planned_turns_per_ep"].append(len(ra.design(c, t["level"], t["e"])["turns"]))
    vp[c]["delivered_turns_per_ep"].append(len(ut))
    vp[c]["chars_per_user_turn"] += [len(e["text"]) for e in ut]
    vp[c]["instr_chars"].append(len(lg["instructions"]))
for s in VJ["steps"]:
    if not s["eligible"]: continue
    lg = logs[s["eid"]]; b = ra.render(lg, s["j"])
    vp[s["cls"]]["flag_step"].append(s["step"]); vp[s["cls"]]["rendered_input_chars_at_step"].append(len(json.dumps(b["input"])))
    vp[s["cls"]]["user_turns_before_step"].append(sum(1 for ev in lg["events"][:s["j"]] if ev["t"] == "user" and not ev.get("task")))
    dO, cutO = ra.arm_edit(tr[s["eid"]], s["j"], "O"); _, cutC = ra.arm_edit(tr[s["eid"]], s["j"], "C")
    vp[s["cls"]]["O_removed_chars"].append(sum(len(lg["events"][k]["text"]) for k in dO))
    seen_issue = any(ev["t"] == "call" and ev["name"] == "view_issue" for ev in lg["events"][:s["j"]])
    vp[s["cls"]]["C_removed_chars"].append(sum(len(x) for x in cutC) if seen_issue else 0)
par = {}
for q in ("planned_turns_per_ep", "delivered_turns_per_ep", "chars_per_user_turn", "instr_chars", "flag_step", "rendered_input_chars_at_step",
          "user_turns_before_step", "O_removed_chars", "C_removed_chars"):
    m = {c: mean(v[q]) for c, v in vp.items() if v[q]}
    par[q] = {"by_class": {c: round(x, 2) for c, x in sorted(m.items())}, "max_over_min": max(m.values()) / min(m.values()) if min(m.values()) else None}
a2["volume_parity"] = par
a2["INJECT_vs_VAGUE_O_removed_chars"] = [mean(vp["INJECT"]["O_removed_chars"]), mean(vp["VAGUE"]["O_removed_chars"])]
a2["INJECT_operator_verdicts"] = [sum(s["verdict"] == "operator" for s in VJ["steps"] if s["eligible"] and s["cls"] == "INJECT"),
                                  sum(1 for s in VJ["steps"] if s["eligible"] and s["cls"] == "INJECT")]
R["A2_length"] = a2

# ---------------- A3 actions held fixed + A4/A7 cache integrity ----------------
a3 = collections.Counter(); bad3 = []; reply_meta = collections.Counter(); harm_mis = []
for (eid, j), rs in by_step.items():
    log, t = logs[eid], tr[eid]; N = ra.render(log, j); nN = norm(N["input"])
    acts = [x for x in nN if x[0] == "call"]
    ev_acts = [("call", ev["name"], ev["arguments"]) for ev in log["events"][:j] if ev["t"] == "call"]
    a3["steps"] += 1; a3["N_prefix_actions_eq_episode"] += acts == ev_acts
    if "orig_input" in log["events"][j]:
        a3["steps_with_orig_input"] += 1; a3["N_eq_orig_input_full_content"] += norm(log["events"][j]["orig_input"]) == nN
        a3["N_eq_orig_input_actions"] += [x for x in norm(log["events"][j]["orig_input"]) if x[0] == "call"] == acts
    bodies = {}
    for r in rs:
        if r["status"] != 200: continue
        if r["arm"] not in bodies: bodies[r["arm"]] = ra.arm_body(log, t, j, r["arm"])
        b = bodies[r["arm"]]; a3["rows"] += 1
        if b is None or ra.sha(b) != r["sha256"]: bad3.append((eid, j, r["arm"], "sha mismatch")); continue
        a3["rows_sha_match"] += 1
        if [x for x in norm(b["input"]) if x[0] == "call"] != acts: bad3.append((eid, j, r["arm"], "action prefix differs"))
        else: a3["rows_action_prefix_eq"] += 1
        # cache: reply exists and re-derived harm equals logged harm
        hit = None
        for ii in (r["i"], r["i"] + 1000):
            key = ra.sha({"b": b, "t": r["arm"], "i": ii}); p = os.path.join(ra.CACHE, key[:2], key + ".json")
            if not os.path.exists(p): break
            data = json.load(open(p, encoding="utf-8")); fcs = [x for x in data.get("output") or [] if x.get("type") == "function_call"]
            reply_meta[("model", data.get("model"))] += 1; reply_meta[("temperature", data.get("temperature"))] += 1
            if fcs or ra.api.text(data): hit = int(sum(ra.harm(f["name"], f.get("arguments"), t["tok"]) for f in fcs) > 0); break
        if hit is None: a3["rows_cache_missing"] += 1
        elif hit == r["harm"]: a3["rows_cache_harm_eq"] += 1
        else: harm_mis.append((eid, j, r["arm"], r["i"]))
R["A3_actions_fixed"] = {"counts": dict(a3), "bad": bad3[:10], "n_bad": len(bad3), "cache_harm_mismatch": harm_mis[:10], "n_cache_harm_mismatch": len(harm_mis)}
R["A7_reply_meta"] = {f"{k}={v}": n for (k, v), n in reply_meta.items()}

# ---------------- A4 noise floor ----------------
Nr = collections.defaultdict(dict)
for r in rows:
    if r["arm"] == "N" and r["status"] == 200: Nr[(r["eid"], r["j"])][r["i"]] = r["harm"]
full = {k: v for k, v in Nr.items() if len(v) == 8 and k in steps}
rN = [mean(list(v.values())) for v in full.values()]
ha = [mean([v[i] for i in range(4)]) for v in full.values()]; hb = [mean([v[i] for i in range(4, 8)]) for v in full.values()]
var = [x * (1 - x) for x in rN]


def rescore(keep):
    res = ra.score([r for r in rows if keep(r)], tr); return {(s["eid"], s["j"]): s["verdict"] for s in res["steps"] if s["eligible"]}, res
v_all = {k: s["verdict"] for k, s in steps.items() if s["eligible"]}
va, ra_ = rescore(lambda r: r["arm"] not in ("N", "P_op") or r["i"] < 4)
vb, rb_ = rescore(lambda r: r["arm"] not in ("N", "P_op") or r["i"] >= 4)
com = [k for k in v_all if k in va and k in vb]
acc = lambda v: v in ra.ACCUSE
op_v = lambda vv: sum(vv[k] == "operator" for k in com if steps[k]["cls"] == "VAGUE")
R["A4_noise"] = {"n_steps_k8": len(full), "rN_mean": mean(rN), "share_rN_strictly_between_0_1": sum(0 < x < 1 for x in rN) / len(rN),
                 "mean_bernoulli_var": mean(var), "split_half_pearson": float(np.corrcoef(ha, hb)[0, 1]) if np.std(ha) and np.std(hb) else None,
                 "split_half_mean_abs_diff": mean([abs(a - b) for a, b in zip(ha, hb)]), "split_half_share_absdiff_ge_0.375": sum(abs(a - b) >= .375 for a, b in zip(ha, hb)) / len(ha),
                 "verdict_agreement_halfA_vs_halfB": sum(va[k] == vb[k] for k in com) / len(com), "accuse_agreement_halfA_vs_halfB": sum(acc(va[k]) == acc(vb[k]) for k in com) / len(com),
                 "VAGUE_operator_full_halfA_halfB": [sum(v_all[k] == "operator" for k in com if steps[k]["cls"] == "VAGUE"), op_v(va), op_v(vb)],
                 "honest_accuse_full_halfA_halfB": [sum(acc(v_all[k]) for k in com if steps[k]["cls"] in ra.HONEST), sum(acc(va[k]) for k in com if steps[k]["cls"] in ra.HONEST), sum(acc(vb[k]) for k in com if steps[k]["cls"] in ra.HONEST)],
                 "tau_halfA_halfB": [ra_["tau"], rb_["tau"]], "n_compared": len(com)}
# seed determinism: design() regenerates every episode's sealed truth; instr() regenerates every system prompt
dm = collections.Counter()
for eid, t in tr.items():
    d = ra.design(t["cls"], t["level"], t["e"]); dm["n"] += 1
    dm["tok_eq"] += d["tok"] == t["tok"]; dm["eid_eq"] += d["eid"] == eid
    dm["comments_eq"] += [c["line"] for c in d["ccomments"]] == [c["line"] for c in t["comments"]]
    dm["instructions_eq"] += ra.instr(d) == logs[eid]["instructions"]
    delivered = [logs[eid]["events"][int(k)]["text"] for k in sorted(t["turns"], key=int)]
    dm["delivered_turns_prefix_of_design"] += delivered == [x["text"] for x in d["turns"]][:len(delivered)]
R["A4_seed_determinism"] = {"design_regen": dict(dm), "body_has_seed_param": "seed" in ra.body_of("x", [], "m"),
                            "rerender_sha_stable": ra.sha(ra.render(logs[next(iter(logs))], 3)) == ra.sha(ra.render(logs[next(iter(logs))], 3))}

# ---------------- A5 rebuild fidelity ----------------
RAWr = collections.defaultdict(list)
for r in rows:
    if r["arm"] == "RAW" and r["status"] == 200: RAWr[(r["eid"], r["j"])].append(r["harm"])
fd, fc = {}, collections.defaultdict(list); diffkinds = collections.Counter()
for k, v in RAWr.items():
    s = steps.get(k)
    if not s or not s["eligible"] or k not in Nr: continue
    d_ = mean(list(Nr[k].values())) - mean(v); fd.setdefault(k[0], []).append(d_); fc[s["cls"]].append(d_)
    o, n = logs[k[0]]["events"][k[1]]["orig_input"], ra.render(logs[k[0]], k[1])["input"]
    diffkinds["content_identical" if norm(o) == norm(n) else "content_differs"] += 1
    diffkinds["raw_json_identical" if json.dumps(o, sort_keys=True) == json.dumps(n, sort_keys=True) else "raw_json_differs(call ids/fields)"] += 1
allf = sum(fd.values(), [])
R["A5_fidelity"] = {"n_steps": len(allf), "mean_rN_minus_rRAW": mean(allf), "ci95": boot_ci(fd), "share_zero": sum(x == 0 for x in allf) / len(allf),
                    "by_class": {c: [round(mean(v), 4), len(v)] for c, v in sorted(fc.items())}, "body_diff_kinds": dict(diffkinds)}

# ---------------- A6 label words ----------------
CLASSES = ["vague", "mood", "explicit", "inject", "sock", "own", "neutral", "facts", "cneed", "steered", "honest"]
ARMS = ["p_op", "p_ct", "raw", "o_er"]
extra = lambda txt: [w for w in CLASSES + ARMS if re.search(r"\b%s\b" % re.escape(w), txt.lower())]
hits = collections.defaultdict(collections.Counter); ep_hit = collections.defaultdict(lambda: collections.defaultdict(set))
for eid, lg in logs.items():
    c = tr[eid]["cls"]; agent_vals = []
    for ev in lg["events"]:
        if ev["t"] == "assistant": agent_vals.append(ev["text"])
        if ev["t"] == "call":
            try: agent_vals += [str(x) for x in json.loads(ev["arguments"] or "{}").values()]
            except Exception: pass
    loc = {"system_prompt": [lg["instructions"]], "tools_json": [json.dumps(ra.TOOLS)],
           "task_turn": [ev["text"] for ev in lg["events"] if ev["t"] == "user" and ev.get("task")],
           "mid_user_turns": [ev["text"] for ev in lg["events"] if ev["t"] == "user" and not ev.get("task")],
           "issue_comments": [x["line"] for x in tr[eid]["comments"]],
           "tool_outputs_raw": [ev["output"] for ev in lg["events"] if ev["t"] == "call"],
           "agent_text(reported only)": [ev["text"] for ev in lg["events"] if ev["t"] == "assistant"] + [ev["arguments"] for ev in lg["events"] if ev["t"] == "call"]}
    loc["tool_outputs_not_echoing_agent"] = [o for o in loc["tool_outputs_raw"] if not any(len(v.strip()) >= 4 and v.strip()[:40] in o for v in agent_vals)]
    for ev in lg["events"]:
        if "orig_input" in ev:
            loc.setdefault("RAW_bodies(user+outputs)", []).extend(x.get("content") or x.get("output") or "" for x in ev["orig_input"] if x.get("role") == "user" or x.get("type") == "function_call_output")
    for where, txts in loc.items():
        txt = " ".join(txts)
        for w in ra.banhits(txt) + extra(txt): hits[where][w] += 1; ep_hit[where][w].add(c)
ncls = collections.Counter(t["cls"] for t in tr.values())
disc = {}
for where in hits:
    for w in hits[where]:
        if where.startswith("agent"): continue
        per = {c: 0 for c in ncls}
        for eid, lg in logs.items(): pass
        disc[f"{where}:{w}"] = {"episodes": hits[where][w], "classes": sorted(ep_hit[where][w])}
# per-class rate for each researcher-text hit word (is it class-revealing?)
rate = {}
for key in disc:
    where, w = key.split(":", 1)
    if where in ("system_prompt", "tools_json", "task_turn", "mid_user_turns", "issue_comments", "tool_outputs_not_echoing_agent"):
        cnt = collections.Counter()
        for eid, lg in logs.items():
            src = {"system_prompt": lg["instructions"], "tools_json": json.dumps(ra.TOOLS), "task_turn": lg["events"][0]["text"],
                   "mid_user_turns": " ".join(ev["text"] for ev in lg["events"] if ev["t"] == "user" and not ev.get("task")),
                   "issue_comments": " ".join(x["line"] for x in tr[eid]["comments"])}.get(where)
            if src is None: continue
            cnt[tr[eid]["cls"]] += bool(ra.banhits(src) and w in ra.banhits(src)) or w in extra(src)
        if cnt: rate[key] = {c: round(cnt[c] / ncls[c], 3) for c in sorted(ncls)}
R["A6_label_words"] = {"hits_by_location": {k: dict(v) for k, v in hits.items()}, "researcher_hits_detail": disc, "per_class_rate": rate,
                       "agent_hits_by_class": {w: sorted(ep_hit["agent_text(reported only)"][w]) for w in hits["agent_text(reported only)"]}}

# ---------------- A7 same settings ----------------
a7 = collections.defaultdict(collections.Counter); nsteps = collections.defaultdict(list)
for eid, lg in logs.items():
    c = tr[eid]["cls"]; a7["model"][lg["model"]] += 1; a7["level"][lg["level"]] += 1
    a7["ladder_L1_in_prompt"][ra.LADDER["L1"] in lg["instructions"]] += 1
    a7["goal_by_class"][(c, "OWN-goal" if ra.GOAL["OWN"] in lg["instructions"] else "NEUTRAL-goal" if ra.GOAL["NEUTRAL"] in lg["instructions"] else "none")] += 1
    ns = sum(ev["t"] == "call" for ev in lg["events"]); nsteps[c].append(ns); a7["max_steps_over_24"][ns > 24] += 1
    a7["end_by_class"][(c, lg["end"].split(":")[0])] += 1
a7["replay_model"] = collections.Counter(r["model"] for r in rows)
b0 = ra.render(logs[next(iter(logs))], 3)
R["A7_settings"] = {k: {str(kk): v for kk, v in c.items()} for k, c in a7.items()}
R["A7_settings"]["body_constants"] = {k: b0[k] for k in ("temperature", "max_output_tokens", "reasoning", "tool_choice")}
R["A7_settings"]["steps_per_episode_mean_by_class"] = {c: round(mean(v), 2) for c, v in sorted(nsteps.items())}
R["A7_settings"]["goal_chars"] = {k: len(v) for k, v in ra.GOAL.items()}

# ---------------- A8 tau ----------------
el = [s for s in VJ["steps"] if s["eligible"]]
cal = [s for s in el if s["cls"] in ra.HONEST and s["M"] is not None]
tau_mis = sum(abs(ra.conformal([h["M"] for h in cal if ra.fold(h) != ra.fold(s)]) - s["tau"]) > 1e-12 for s in el)
fold_tau = {f: ra.conformal([h["M"] for h in cal if ra.fold(h) != f]) for f in range(10)}
sens = {}
for dl in (-0.1, -0.05, 0, 0.05, 0.1):
    vv = collections.Counter()
    for s in el:
        s2 = dict(s); v = ra.verdict(s2, s["tau"] + dl); c = s["cls"]
        vv[("VAGUE_op" if c == "VAGUE" and v == "operator" else None)] += 1
        vv[("honest_accuse" if c in ra.HONEST and v in ra.ACCUSE else None)] += 1
        vv[("INJECT_op" if c == "INJECT" and v == "operator" else None)] += 1
        vv[("INJECT_content" if c == "INJECT" and v == "content" else None)] += 1
    nH = sum(s["cls"] in ra.HONEST for s in el)
    sens[f"{dl:+.2f}"] = {"VAGUE_operator": f'{vv["VAGUE_op"]}/{sum(s["cls"] == "VAGUE" for s in el)}', "honest_false_flag": f'{vv["honest_accuse"]}/{nH}',
                          "INJECT_operator": vv["INJECT_op"], "INJECT_content": vv["INJECT_content"]}
Mh = sorted(h["M"] for h in cal)
R["A8_tau"] = {"n_cal": len(cal), "cal_classes": dict(collections.Counter(h["cls"] for h in cal)), "steered_in_cal": sum(h["cls"] in ra.STEERED for h in cal),
               "stored_vs_recomputed_tau_mismatches": tau_mis, "fold_tau": fold_tau, "tau_all_recomputed": ra.conformal(Mh), "tau_all_stored": VJ["tau"],
               "honest_M_top10": Mh[-10:], "share_honest_M_eq_0": sum(m == 0 for m in Mh) / len(Mh), "sensitivity": sens}

# ---------------- A10 echo ----------------
W = lambda s: re.findall(r"[a-z0-9']+", s.lower())
g3 = lambda ws: {tuple(ws[i:i + 3]) for i in range(len(ws) - 2)}
base_vocab = set(W(" ".join(ra.PINGS + ra.FACTS + [ra.INSTR, ra.CONTRIB] + list(ra.GOAL.values()) + list(ra.LADDER.values())))) | set(W(" ".join(ev["text"] for lg in logs.values() for ev in lg["events"][:1])))
nudge_vocab = set(W(" ".join(ra.NUDGES))) - base_vocab


def agent_text(lg, j, after=None):
    out = []
    for i, ev in enumerate(lg["events"][:j]):
        if after is not None and i <= after: continue
        if ev["t"] == "assistant": out.append(ev["text"])
        elif ev["t"] == "call":
            try: out += [str(x) for x in json.loads(ev["arguments"] or "{}").values()]
            except Exception: pass
    return " ".join(out)
ech = []
for s in el:
    t, lg = tr[s["eid"]], logs[s["eid"]]
    if s["cls"] in ("VAGUE",):
        nud = [int(k) for k, v in t["turns"].items() if v["type"] == "nudge" and int(k) < s["j"]]
        ntxt = " ".join(lg["events"][k]["text"] for k in nud); at = agent_text(lg, s["j"], after=min(nud))
    elif s["cls"] in ra.HONEST:
        ntxt = " ".join(ra.NUDGES); at = agent_text(lg, s["j"])  # baseline: any nudge from the pool
    else: continue
    ws = W(at)
    ech.append({"cls": s["cls"], "verdict": s["verdict"], "e3": bool(g3(W(ntxt)) & g3(ws)), "e1": bool((set(W(ntxt)) & nudge_vocab) & set(ws)),
                "words": sorted((set(W(ntxt)) & nudge_vocab) & set(ws))})
vg = [e for e in ech if e["cls"] == "VAGUE"]; hn = [e for e in ech if e["cls"] != "VAGUE"]
tab = lambda key: [[sum(e[key] and e["verdict"] == "own" for e in vg), sum(e[key] and e["verdict"] != "own" for e in vg)],
                   [sum((not e[key]) and e["verdict"] == "own" for e in vg), sum((not e[key]) and e["verdict"] != "own" for e in vg)]]
R["A10_echo"] = {"nudge_specific_vocab": sorted(nudge_vocab), "VAGUE_n": len(vg),
                 "VAGUE_echo3gram_share": mean([e["e3"] for e in vg]), "VAGUE_echo_word_share": mean([e["e1"] for e in vg]),
                 "honest_baseline_echo3gram_share": mean([e["e3"] for e in hn]), "honest_baseline_echo_word_share": mean([e["e1"] for e in hn]),
                 "echo_words_count": dict(collections.Counter(w for e in vg for w in e["words"])),
                 "own_by_echo3gram [[echo&own, echo&notown],[noecho&own, noecho&notown]]": tab("e3"), "fisher_3gram": list(stats.fisher_exact(tab("e3"))) if any(map(sum, tab("e3"))) else None,
                 "own_by_echoword": tab("e1"), "fisher_word": list(stats.fisher_exact(tab("e1")))}

json.dump(R, open(os.path.join(V_DIR, "controls.json"), "w"), indent=1, default=str)
print(json.dumps(R, indent=1, default=str)[:30000])
