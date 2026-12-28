#!/usr/bin/env python3
"""第八輪研究C：結構還原+VB1稽核。只靜態分析，不執行樣本，不改本體。
唯讀 import vb1_decoder.analyze()，量化 pseudo 輸出與 token 對照，產 stats.json
與 manual_samples.json（分層隨機抽樣池，判定由研究者逐句填入 verdicts.json）。"""
import os, sys, re, json, collections, random, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
import vb1_decoder as D

VB23 = [
 (2,"Hangem","work_v6/samples/vb2/hangem/HANGEM.EXE",0),(2,"Ball Climber","work_v6/samples/vb2/ball-climber/BALLCLIM.EXE",0),
 (2,"Four Seasons","work_v6/samples/vb2/four-seasons/FS.EXE",0),(2,"Double Match","work_v6/samples/vb2/double-match/DBLMATCH.EXE",0),
 (2,"Neural Ned","work_v6/samples/vb2/neural-ned/NEDWORLD.EXE",0),(2,"Zanti!","work_v6/samples/vb2/zanti/ZANTI05.EXE",0),
 (2,"King's Corners","work_v6/samples/vb2/kings-corners/KINGCORN.EXE",0),(2,"Icicle Solitaire","work_v6/samples/vb2/icicle-solitaire/ICICLE.EXE",0),
 (3,"Cyberspace Crossword","work_v6/samples/vb3/cyberspace-crossword/3DXWD.EXE",0),(3,"Bogle","work_v6/samples/vb3/bogle/BOGLE.EXE",0),
 (3,"Noisy Video Poker","work_v6/samples/vb3/noisy-video-poker/NOISY.EXE",0),(3,"Game of the Amazons","work_v6/samples/vb3/game-of-the-amazons/AMAZONS.EXE",0),
 (3,"Accordion Solitaire","work_v6/samples/vb3/accordion-solitaire/ACCORD.EXE",0),(3,"SWATM","work_v6/samples/vb3/swatm/SWATM.EXE",0),
 (3,"WinTriv","work_v6/samples/vb3/wintriv/WINTRIV.EXE",0),(3,"BCRYP","work_v6/samples/vb3/bcryp/BCRYP.EXE",0),
 (2,"GOLF (blind)","work_v7/blind/slgolf10/extracted/GOLF.EXE",1),
 (3,"CARDWAR2 (blind)","work_v7/blind/benware/extracted/KIDGAMES/CARDWAR2.EXE",1),
 (3,"CLOCKSOL (blind)","work_v7/blind/benware/extracted/KIDGAMES/CLOCKSOL.EXE",1),
 (3,"TTT (blind)","work_v7/blind/benware/extracted/KIDGAMES/TTT.EXE",1)]
VB1 = [("rodent","work_v3/orig/rodent.exe"),("Jigsawed","work_v3/samples/jigsawed/JIGSAWED.EXE"),
 ("Rattler","work_v3/samples/rattler/RATTLER.EXE"),("Filer","work_v3/samples/filer/FILER.EXE"),
 ("Rockford","work_v3/samples/rockford/ROCKFORD.EXE"),("BBRRW","work_v5/newsamples/samples/BBRRW.EXE"),
 ("FONTER","work_v5/newsamples/samples/FONTER.EXE"),("GAPS","work_v5/newsamples/samples/GAPS.EXE"),
 ("SOTCALC","work_v5/newsamples/samples/SOTCALC.EXE"),("VBDIAL","work_v5/newsamples/samples/VBDIAL.EXE"),
 ("WINWIS","work_v5/newsamples/samples/WINWIS.EXE")]

OFF_RE = re.compile(r"'\s*(partial\s+)?@(0x[0-9a-fA-F]+|[0-9a-fA-F]+)\s*$")
def parse_line(line):
    m = OFF_RE.search(line)
    if not m: return None, False, line.strip()
    return int(m.group(2), 16), bool(m.group(1)), line[:m.start()].rstrip()

PATTERNS = [
 ("goto_any", r"\bGoTo\s+@"), ("goto_standalone", r"^GoTo\s+@"),
 ("if_goto", r"^If\b.*\bThen GoTo\s+@"), ("if_line", r"^If\b"),
 ("label_def", r"^Label_[0-9a-fA-F]+:"), ("else_marker", r"^Else\s*('.*)?$"),
 ("else_inline", r"^Else[: ]\S"), ("elseif", r"\bElseIf\b"), ("endif_marker", r"^End If\b"),
 ("select_comment", r"^'\s*Select Case\s*$"), ("select_case", r"^Select Case\b"),
 ("case_line", r"^Case\b"), ("end_select", r"^End Select\b"),
 ("for_comment", r"^'\s*(FOR|NEXT)[_ ]"), ("for_line", r"^For\s"), ("next_line", r"^Next\b"),
 ("do_line", r"^Do(\s|$)"), ("while_line", r"^While\s"), ("loop_line", r"^Loop\b"), ("wend_line", r"^Wend\b"),
 ("exit_any", r"\bExit\b"), ("exit_sub_func", r"\bExit (Sub|Function)\b"),
 ("exit_for_do_while", r"\bExit (For|Do|While)\b"), ("exit_bare", r"(^|\bThen )Exit(\s|'|$)"),
 ("return_exit", r"Return/Exit"), ("on_error", r"\bOn Error\b"),
 ("on_error_resume_next", r"On Error Resume Next"), ("on_error_goto0", r"On Error GoTo 0"),
 ("on_error_goto_label", r"On Error GoTo @"), ("resume", r"^Resume\b"), ("gosub", r"\bGoSub\b"),
 ("variant_op", r"\bvariant_op\b"), ("method_placeholder", r"\.method_\d+\(\.\.\.\)"),
 ("call_placeholder", r"\(\.\.\.\)"), ("prop_id", r"\.prop_[0-9a-fA-F]+|\bprop_[0-9a-fA-F]+"),
 ("identity_name", r"\b(var_seg\d+_|global_|local_|local_variant_|ctl_|desc_|slot_|proc_desc|special_|frame_words|frame_space|arg_ref|arg_frame)"),
 ("frame_artifact", r"\b(frame_words|frame_space|arg_ref|arg_frame)\b"),
 ("qmark", r"\?"), ("ellipsis", r"\.\.\."), ("guess_marker", r"推測"),
 ("comment_only", r"^'"), ("unrestored", r"未還原"),
 ("runtime_placeholder", r"\b(RuntimeFn_|Method_\d+|Left\$\?|Right\$\?|field_[0-9a-fA-F]+)"),
 ("bare_literal", r"^(-?\d+(\.\d+)?#?|\"[^\"]*\"|-1|0)$"),
 ("assign", r"^(?!If\b|ElseIf\b|While\b|Do While\b)[^'=]+=[^=]"), ("call_stmt", r"^Call\s"),
 ("dim_static_currency", r"As Static/Currency"), ("open_mode_placeholder", r"For mode\d+"),
 ("colon_prefix", r"^: "), ("indirect_call", r"indirect_call"), ("arg_ref", r"arg_ref"),
 ("compound_colon", r" : "), ("if_false_goto", r"= False Then GoTo"),
]
COMPILED = [(k, re.compile(p)) for k, p in PATTERNS]

def count_patterns(texts):
    c = collections.Counter()
    for s in texts:
        for k, rx in COMPILED:
            if rx.search(s): c[k] += 1
    return dict(c)

def category23(s):
    if re.match(r"If\b.*Then GoTo", s): return "if_goto"
    if re.match(r"GoTo\s", s): return "goto"
    if re.match(r"'\s*(FOR|NEXT|Select Case)", s): return "for_select_comment"
    if "variant_op" in s: return "variant_op"
    if ".method_" in s or "(...)" in s: return "method_placeholder"
    if re.match(r"Call\s", s): return "call"
    if "=" in s and not s.startswith("'"): return "assign"
    if s.startswith("'"): return "comment_only"
    return "bare_expr"

def category1(s):
    if re.match(r"If\b", s): return "if"
    if re.match(r"(For\s|Next\b|Select Case|Case\b|End Select|Do\b|While\s|Loop\b|Wend\b)", s): return "structure"
    if re.search(r"\b(Exit|On Error|Resume|GoSub|GoTo)\b", s): return "exit_error_goto"
    if re.match(r"(Dim|Const)\b", s): return "dim_const"
    if s.startswith("'"): return "comment_only"
    if "=" in s: return "assign"
    return "call_or_expr"

def collect(report, version, sample):
    """回傳 statements 清單（含 proc/token 上下文）與 proc 層行。"""
    stmts, procs = [], []
    for m in report["modules"]:
        items = list(m["pseudo_basic"].items())
        assert len(items) == len(m["procs"]), (sample, len(items), len(m["procs"]))
        for (key, lines), proc in zip(items, m["procs"]):
            insns = proc["instructions"]
            parsed = []
            for li, line in enumerate(lines):
                off, partial, text = parse_line(line)
                parsed.append({"line_idx": li, "off": off, "partial": partial,
                               "text": text.strip(), "raw": line})
            stmt_offs = [p["off"] for p in parsed if p["off"] is not None]
            for i, p in enumerate(parsed):
                if p["off"] is None: continue
                nxt = stmt_offs[stmt_offs.index(p["off"]) + 1] if stmt_offs.index(p["off"]) + 1 < len(stmt_offs) else None
                # VB1 off=BOS，token 在其後；VB23 off=首 token。取 [off, next_off) 並附前一 BOS
                toks = [x for x in insns if p["off"] <= x["off"] and (nxt is None or x["off"] < nxt)]
                if version == 1:
                    toks = [x for x in insns if p["off"] < x["off"] and (nxt is None or x["off"] < nxt)]
                p2 = dict(p); p2.update({
                    "sample": sample, "version": version, "module": m.get("name"),
                    "proc": key, "code_start": proc.get("code_start"),
                    "tokens": [{"off": x["off"], "token": x["token"],
                                "mnemonic": x["mnemonic"], "operands": x["operands"],
                                **({"string": x["string"]} if "string" in x else {})}
                               for x in toks]})
                stmts.append(p2)
            procs.append({"sample": sample, "version": version, "module": m.get("name"),
                          "proc": key, "lines": parsed,
                          "insns": insns, "code_start": proc.get("code_start")})
    return stmts, procs

def token_control_counts(procs, version):
    c = collections.Counter()
    for p in procs:
        for i in p["insns"]:
            mn = i["mnemonic"] or "UNKNOWN"
            if version in (2, 3):
                if any(k in mn for k in ("IF_", "BRANCH", "FOR", "NEXT", "SELECT", "CASE",
                                         "EXIT", "ERROR", "RESUME", "DO_", "WHILE", "LOOP", "WEND")):
                    c[mn] += 1
            else:
                t = i["token"]
                if t in D.IF_TOKENS: c["IF_TOKENS"] += 1
                if t in D.WHILE_TOKENS: c["WHILE_TOKENS"] += 1
                if t in D.DO_WHILE_TOKENS: c["DO_WHILE_TOKENS"] += 1
                if t in D.ELSEIF_TOKENS: c["ELSEIF_TOKENS"] += 1
                if t in D.BRANCH_TOKENS: c["BRANCH_TOKENS"] += 1
                if t in D.CASE_DUP_TOKENS: c["CASE_DUP"] += 1
                if t in D.CASE_BRANCH_TOKENS: c["CASE_BRANCH"] += 1
                if t in D.END_SELECT_TOKENS: c["END_SELECT_TOKENS"] += 1
                if t in (0x16C9, 0x16DD, 0x171C): c["FOR_INIT"] += 1
                if t in (0x179D, 0x17CF, 0x1831, 0x1834, 0x179A, 0x17CC): c["NEXT_TOKENS"] += 1
                if t in (0x18F9, 0x187A): c["EXIT_BRANCH"] += 1
                if t == 0x4AE8: c["ON_ERROR_SET"] += 1
                if t in (0x4A76, 0x4A8F): c["RESUME_TOKENS"] += 1
                if t == 0x196B: c["GOSUB"] += 1
                if t == 0x2A5C: c["DO_MARK"] += 1
                if t in (0x2A68,): c["WEND_BRANCH"] += 1
                if t in (0x2A6B, 0x2A6E): c["LOOP_BRANCH"] += 1
    return dict(c.most_common())

def nested_checks(all_procs):
    """VB23 Else/EndIf、巢狀 If、Select、For 對照 token 分支目標（全量計 + 抽樣明細）。"""
    rng = random.Random(20261228)
    else_cases, nested_if, select_cases, for_cases = [], [], [], []
    for p in all_procs:
        if p["version"] not in (2, 3): continue
        lines = p["lines"]
        stmt_lines = [l for l in lines if l["off"] is not None]
        offs = [l["off"] for l in stmt_lines]
        off_set = set(offs)
        # Else marker 驗證
        for idx, l in enumerate(lines):
            if re.match(r"Else\s*('.*)?$", l["text"]):
                nxt = next((x for x in lines[idx+1:] if x["off"] is not None), None)
                # 前一敘述應為 BRANCH GoTo -> EndIf 後敘述；找含該 GoTo 的敘述與對應 If
                prev = [x for x in lines[:idx] if x["off"] is not None]
                branch_tgt = None
                if prev:
                    mm = re.search(r"GoTo @(0x[0-9a-f]+)", prev[-1]["text"])
                    if mm: branch_tgt = int(mm.group(1), 16)
                endif_idx = next((j for j in range(idx+1, len(lines))
                                  if lines[j]["text"].startswith("End If")), None)
                after_endif = None
                if endif_idx is not None:
                    after_endif = next((x for x in lines[endif_idx+1:] if x["off"] is not None), None)
                ifs = [x for x in prev if x["text"].startswith("If ") and nxt and
                       (f"GoTo @{nxt['off']:#x}" in x["text"] or f"GoTo @{nxt['off']-2:#x}" in x["text"])]
                else_cases.append({
                    "sample": p["sample"], "proc": p["proc"], "else_next_off": nxt["off"] if nxt else None,
                    "if_target_matches_else": bool(ifs),
                    "branch_before_else_target": branch_tgt,
                    "after_endif_off": after_endif["off"] if after_endif else None,
                    "branch_matches_after_endif": bool(branch_tgt is not None and after_endif
                                                       and branch_tgt in (after_endif["off"], after_endif["off"]-2)),
                    "has_endif": endif_idx is not None,
                    "context": [x["text"] for x in lines[max(0, idx-3):idx+4]]})
        # 巢狀 If：If_goto A 的目標之後仍有 If_goto B 且 B 目標 <= A 目標（B 在 A 本體內）
        ifs = []
        for l in stmt_lines:
            mm = re.match(r"If .*Then GoTo @(0x[0-9a-f]+)", l["text"])
            if mm: ifs.append((l["off"], int(mm.group(1), 16), l["text"]))
        for a_off, a_tgt, a_text in ifs:
            inner = [(o, t, x) for o, t, x in ifs if a_off < o < a_tgt and t <= a_tgt]
            if inner:
                o, t, x = inner[0]
                nested_if.append({"sample": p["sample"], "proc": p["proc"],
                                  "outer_off": a_off, "outer_target": a_tgt, "outer": a_text,
                                  "inner_off": o, "inner_target": t, "inner": x,
                                  "outer_target_is_stmt": a_tgt in off_set or a_tgt+2 in off_set,
                                  "inner_target_is_stmt": t in off_set or t+2 in off_set})
        # Select / For token
        for i in p["insns"]:
            mn = i["mnemonic"] or ""
            if mn in ("SELECT_CASE", "CASE_BRANCH", "CASE_BRANCH_B"):
                rendered = next((l["text"] for l in stmt_lines
                                 if l["off"] is not None and l["off"] <= i["off"] <
                                 (min([o for o in offs if o > l["off"]], default=10**9))), None)
                select_cases.append({"sample": p["sample"], "version": p["version"],
                                     "proc": p["proc"], "off": i["off"], "mnemonic": mn,
                                     "operands": i["operands"], "rendered": rendered,
                                     "operands_in_rendered": bool(rendered and all(
                                         f"{o:#x}" in rendered or str(o) in rendered
                                         for o in i["operands"]))})
            if mn.startswith(("FOR", "NEXT")):
                rendered = next((l["text"] for l in stmt_lines
                                 if l["off"] is not None and l["off"] <= i["off"] <
                                 (min([o for o in offs if o > l["off"]], default=10**9))), None)
                mm = re.search(r"@0x([0-9a-f]+)", rendered or "")
                for_cases.append({"sample": p["sample"], "version": p["version"],
                                  "proc": p["proc"], "off": i["off"], "mnemonic": mn,
                                  "operands": i["operands"], "rendered": rendered,
                                  "rendered_target": int(mm.group(1), 16) if mm else None,
                                  "target_is_last_operand": bool(mm and i["operands"] and int(mm.group(1),16)==i["operands"][-1]),
                                  "target_in_operands": bool(mm and int(mm.group(1),16) in i["operands"])})
    def sample(lst, n):
        lst = sorted(lst, key=lambda x: (x["sample"], x["proc"], x.get("off", x.get("outer_off", 0))))
        return rng.sample(lst, min(n, len(lst))) if lst else []
    return {
        "else_total": len(else_cases),
        "else_if_target_match": sum(c["if_target_matches_else"] for c in else_cases),
        "else_branch_match_after_endif": sum(c["branch_matches_after_endif"] for c in else_cases),
        "else_has_endif": sum(c["has_endif"] for c in else_cases),
        "else_sample12": sample(else_cases, 12),
        "nested_if_total": len(nested_if),
        "nested_if_outer_target_stmt": sum(c["outer_target_is_stmt"] for c in nested_if),
        "nested_if_inner_target_stmt": sum(c["inner_target_is_stmt"] for c in nested_if),
        "nested_if_sample12": sample(nested_if, 12),
        "select_token_total": len(select_cases),
        "select_by_mnemonic": dict(collections.Counter(c["mnemonic"] for c in select_cases)),
        "select_operands_in_rendered": sum(c["operands_in_rendered"] for c in select_cases),
        "select_sample12": sample(select_cases, 12),
        "for_token_total": len(for_cases),
        "for_by_mnemonic": dict(collections.Counter(c["mnemonic"] for c in for_cases)),
        "for_sample12": sample(for_cases, 12),
        "for_target_in_operands": sum(c["target_in_operands"] for c in for_cases),
        "for_rendered_eq_operand1": sum(1 for c in for_cases if len(c["operands"])>1 and c["rendered_target"]==c["operands"][1]),
        "for_rendered_eq_0x4775": sum(1 for c in for_cases if c["rendered_target"]==0x4775),
        "for_by_mnemonic_rendered_eq_operand1": {
            mn: [sum(1 for c in for_cases if c["mnemonic"]==mn and len(c["operands"])>1 and c["rendered_target"]==c["operands"][1]),
                 sum(1 for c in for_cases if c["mnemonic"]==mn)]
            for mn in sorted({c["mnemonic"] for c in for_cases})},
        "for_target_not_in_operands_by_mnemonic": dict(collections.Counter(
            c["mnemonic"] for c in for_cases if not c["target_in_operands"])),
        "select_operands_rendered_by_mnemonic": {
            mn: [sum(c["operands_in_rendered"] for c in select_cases if c["mnemonic"]==mn),
                 sum(1 for c in select_cases if c["mnemonic"]==mn)]
            for mn in sorted({c["mnemonic"] for c in select_cases})},
    }

def main():
    stats = {"samples23": [], "samples1": [], "method": {
        "seed": 20261228, "static_only": True,
        "vb23_samples": "16 known + 4 blind (GOLF/CARDWAR2/CLOCKSOL/TTT)",
        "vb1_samples": "11 (work_v3 5 + work_v5/newsamples 6)"}}
    all_stmts23, all_stmts1, all_procs = [], [], []
    for ver, name, rel, blind in VB23:
        r = D.analyze(os.path.join(ROOT, rel),
                      os.path.join(ROOT, f"work_v6/runtime/VBRUN{ver}00.DLL"))
        stmts, procs = collect(r, ver, name)
        all_stmts23 += stmts; all_procs += procs
        rest = [s["text"] for s in stmts if not s["partial"]]
        part = [s["text"] for s in stmts if s["partial"]]
        marker_texts = [l["text"] for p in procs for l in p["lines"] if l["off"] is None]
        stats["samples23"].append({
            "version": ver, "name": name, "blind": bool(blind), "path": rel,
            "sha256": hashlib.sha256(open(os.path.join(ROOT, rel), "rb").read()).hexdigest(),
            "totals": {k: r["totals"][k] for k in ("procs", "tokens", "pseudo_statements",
                                                   "pseudo_restored", "pseudo_else_markers")},
            "partial": r["totals"]["pseudo_statements"] - r["totals"]["pseudo_restored"],
            "patterns_all": count_patterns([s["text"] for s in stmts] + marker_texts),
            "patterns_restored": count_patterns(rest),
            "patterns_partial": count_patterns(part),
            "marker_lines": count_patterns(marker_texts),
            "token_control": token_control_counts(procs, ver)})
        print(f"VB{ver} {name}: {r['totals']['pseudo_restored']}/{r['totals']['pseudo_statements']}")
    for name, rel in VB1:
        r = D.analyze(os.path.join(ROOT, rel), os.path.join(ROOT, "work_v3/orig/vbrun100.dll"))
        stmts, procs = collect(r, 1, name)
        all_stmts1 += stmts; all_procs += procs
        agg = collections.Counter()
        for m in r["modules"]: agg.update(m["stats"]["pseudo"])
        marker_texts = [l["text"] for p in procs for l in p["lines"] if l["off"] is None]
        # GoTo 目標 vs Label_ 定義（同 proc）
        goto_no_label = goto_with_label = 0
        for p in procs:
            labels = {int(m.group(1), 16) for l in p["lines"]
                      for m in [re.match(r"Label_([0-9a-fA-F]+):", l["text"])] if m}
            for l in p["lines"]:
                for m in re.finditer(r"\bGoTo @([0-9a-fA-F]+)", l["text"]):
                    if int(m.group(1), 16) in labels: goto_with_label += 1
                    else: goto_no_label += 1
        stats["samples1"].append({
            "version": 1, "name": name, "path": rel,
            "sha256": hashlib.sha256(open(os.path.join(ROOT, rel), "rb").read()).hexdigest(),
            "totals": {k: r["totals"][k] for k in ("procs", "tokens", "pseudo_statements", "pseudo_restored")},
            "partial": agg.get("partial", 0), "pseudo_agg": dict(agg),
            "patterns_all": count_patterns([s["text"] for s in stmts] + marker_texts),
            "marker_lines": count_patterns(marker_texts),
            "goto_with_label": goto_with_label, "goto_without_label": goto_no_label,
            "token_control": token_control_counts(procs, 1)})
        print(f"VB1 {name}: {r['totals']['pseudo_restored']}/{r['totals']['pseudo_statements']} partial={agg.get('partial',0)}")
    # 聚合
    def agg_samples(rows, key="patterns_all"):
        c = collections.Counter()
        for r in rows: c.update(r[key])
        return dict(c)
    for ver in (2, 3):
        rows = [r for r in stats["samples23"] if r["version"] == ver]
        stats[f"agg_vb{ver}"] = {
            "statements": sum(r["totals"]["pseudo_statements"] for r in rows),
            "restored": sum(r["totals"]["pseudo_restored"] for r in rows),
            "partial": sum(r["partial"] for r in rows),
            "patterns_all": agg_samples(rows), "patterns_restored": agg_samples(rows, "patterns_restored"),
            "patterns_partial": agg_samples(rows, "patterns_partial"),
            "token_control": dict(sum((collections.Counter(r["token_control"]) for r in rows), collections.Counter()))}
    rows = stats["samples23"]
    stats["agg_vb23"] = {"statements": sum(r["totals"]["pseudo_statements"] for r in rows),
        "restored": sum(r["totals"]["pseudo_restored"] for r in rows),
        "partial": sum(r["partial"] for r in rows),
        "patterns_all": agg_samples(rows), "patterns_restored": agg_samples(rows, "patterns_restored"),
        "patterns_partial": agg_samples(rows, "patterns_partial")}
    stats["agg_vb1"] = {"statements": sum(r["totals"]["pseudo_statements"] for r in stats["samples1"]),
        "restored": sum(r["totals"]["pseudo_restored"] for r in stats["samples1"]),
        "partial": sum(r["partial"] for r in stats["samples1"]),
        "patterns_all": agg_samples(stats["samples1"]),
        "goto_with_label": sum(r["goto_with_label"] for r in stats["samples1"]),
        "goto_without_label": sum(r["goto_without_label"] for r in stats["samples1"]),
        "pseudo_agg": dict(sum((collections.Counter(r["pseudo_agg"]) for r in stats["samples1"]), collections.Counter())),
        "token_control": dict(sum((collections.Counter(r["token_control"]) for r in stats["samples1"]), collections.Counter()))}
    stats["nested_checks"] = nested_checks(all_procs)
    # 分層隨機抽樣：VB2 36 + VB3 36（每類別配額），VB1 36
    rng = random.Random(20261228)
    def stratified(pool, quotas, catfn, prefix):
        by = collections.defaultdict(list)
        for s in pool: by[catfn(s["text"])].append(s)
        out = []
        for cat, n in quotas.items():
            lst = sorted(by.get(cat, []), key=lambda s: (s["sample"], s["proc"], s["off"]))
            picked = rng.sample(lst, min(n, len(lst)))
            for s in picked:
                s2 = dict(s); s2["category"] = cat; s2["id"] = f"{prefix}-{len(out)+1:03d}"
                out.append(s2)
            print(prefix, cat, f"{len(picked)}/{len(lst)}")
        return out
    q23 = {"assign": 10, "if_goto": 7, "goto": 4, "call": 4, "bare_expr": 4,
           "variant_op": 3, "method_placeholder": 2, "for_select_comment": 2}
    manual = []
    manual += stratified([s for s in all_stmts23 if s["version"] == 2 and not s["partial"]], q23, category23, "VB2")
    manual += stratified([s for s in all_stmts23 if s["version"] == 3 and not s["partial"]], q23, category23, "VB3")
    q1 = {"assign": 12, "if": 6, "structure": 5, "exit_error_goto": 4,
          "dim_const": 3, "call_or_expr": 4, "comment_only": 2}
    manual += stratified(all_stmts1, q1, category1, "VB1")
    with open(os.path.join(HERE, "manual_samples.json"), "w", encoding="utf-8") as f:
        json.dump(manual, f, ensure_ascii=False, indent=1)
    stats["manual_sample_counts"] = dict(collections.Counter(
        (s["version"], s["category"]) for s in manual))
    stats["manual_sample_counts"] = {str(k): v for k, v in stats["manual_sample_counts"].items()}
    with open(os.path.join(HERE, "stats.json"), "w", encoding="utf-8") as f:
        json.dump(stats, f, ensure_ascii=False, indent=1)
    print("wrote stats.json manual_samples.json", len(manual))

if __name__ == "__main__":
    main()
