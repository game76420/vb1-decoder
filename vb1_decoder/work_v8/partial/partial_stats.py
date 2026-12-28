#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第八輪研究A：VB2/VB3 partial 敘述根因分類盤點（只研究，不改 vb1_decoder.py）。

方法
----
`_vb23_pseudo_proc` 內的 `reasons` Counter 未匯出。本腳本以
inspect.getsource 複製該函式原始碼，做四處最小注入（每處 assert 恰出現 1 次）：
  1. 函式改名；2. 新增 stmt_records 清單；
  3. 每敘述處理前快照 reasons；4. 處理後記錄 reasons 差分（delta）、
     token 清單與 rendered 文字，並回傳 stmt_records。
注入版在「模組命名空間的副本」中 exec，不改 vb1_decoder.py 檔案、
不改模組本體函式。之後 monkeypatch 模組的 `_vb23_pseudo_proc` 為包裝器：
每個程序同時跑原函式與注入版，assert lines 與 stats 逐程序全等；
再跑完整 analyze()，assert 逐支 statements/restored 與 analyze() totals
一致，並與第七輪已公布數字（16 支 stats_v7.json + 盲測 4 支
work_v7/blind/results.json，含未登記 test_samples 的 CLOCKSOL）對帳。

樣本/runtime 只靜態分析（analyze 讀檔解析），絕不執行。

口徑
----
- 敘述 = _vb23_pseudo_proc 以 BOS 切分、meaningful 過濾後保留的敘述
  （分母同第七輪 pseudo_statements；Else/End If 標記行不計敘述）。
- partial = 該敘述處理期間 reasons 總數增加（原碼 partial 定義）。
- 含根因敘述數 stmt_with：delta 含該根因的敘述數。
- 唯一根因敘述數 stmt_sole：delta 的根因種類恰只有該一種的敘述數
  （修好該根因「至多」能直接轉 restored 的上界；同種多 token 仍算唯一）。
- token次數 token_events：delta 計數總和。family/unknown/explicit/call
  為 token 事件；underflow 為 pop 失敗次數（一次 pop 一計，非 token 本身）。
- 保守渲染（不計 partial、語意缺漏但計 restored）：分 token 層
  （該敘述含觸發該保守分支的 token，family/unknown 先行攔截者不計，
  因其實際走 partial 分支）與 rendered 層（最終渲染文字含標記，
  含跨敘述堆疊攜帶進來的 placeholder）兩種口徑，皆分 restored/partial。
"""
import collections
import hashlib
import inspect
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DECODER_DIR = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, DECODER_DIR)
import vb1_decoder as D  # noqa: E402

RT = {2: os.path.join(DECODER_DIR, "work_v6/runtime/VBRUN200.DLL"),
      3: os.path.join(DECODER_DIR, "work_v6/runtime/VBRUN300.DLL")}

# (相對路徑, 版本, 第七輪 pseudo_restored, 第七輪 pseudo_statements, 來源)
# 前 16 支：work_v7/stats_v7.json；盲測 4 支：work_v7/blind/results.json
SAMPLES = [
    ("work_v6/samples/vb2/hangem/HANGEM.EXE", 2, 968, 1176, "known"),
    ("work_v6/samples/vb2/ball-climber/BALLCLIM.EXE", 2, 104, 210, "known"),
    ("work_v6/samples/vb2/four-seasons/FS.EXE", 2, 766, 1188, "known"),
    ("work_v6/samples/vb2/double-match/DBLMATCH.EXE", 2, 498, 910, "known"),
    ("work_v6/samples/vb2/neural-ned/NEDWORLD.EXE", 2, 1326, 1640, "known"),
    ("work_v6/samples/vb2/zanti/ZANTI05.EXE", 2, 412, 570, "known"),
    ("work_v6/samples/vb2/kings-corners/KINGCORN.EXE", 2, 722, 985, "known"),
    ("work_v6/samples/vb2/icicle-solitaire/ICICLE.EXE", 2, 121, 270, "known"),
    ("work_v7/blind/slgolf10/extracted/GOLF.EXE", 2, 118, 150, "blind"),
    ("work_v6/samples/vb3/cyberspace-crossword/3DXWD.EXE", 3, 7170, 9125, "known"),
    ("work_v6/samples/vb3/bogle/BOGLE.EXE", 3, 441, 1025, "known"),
    ("work_v6/samples/vb3/noisy-video-poker/NOISY.EXE", 3, 563, 1043, "known"),
    ("work_v6/samples/vb3/game-of-the-amazons/AMAZONS.EXE", 3, 375, 681, "known"),
    ("work_v6/samples/vb3/accordion-solitaire/ACCORD.EXE", 3, 78, 257, "known"),
    ("work_v6/samples/vb3/swatm/SWATM.EXE", 3, 1085, 1443, "known"),
    ("work_v6/samples/vb3/wintriv/WINTRIV.EXE", 3, 182, 228, "known"),
    ("work_v6/samples/vb3/bcryp/BCRYP.EXE", 3, 4905, 5249, "known"),
    ("work_v7/blind/benware/extracted/KIDGAMES/CARDWAR2.EXE", 3, 192, 519, "blind"),
    ("work_v7/blind/benware/extracted/KIDGAMES/CLOCKSOL.EXE", 3, 161, 490, "blind"),
    ("work_v7/blind/benware/extracted/KIDGAMES/TTT.EXE", 3, 297, 591, "blind"),
]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# ---------------------------------------------------------------- 注入版
def build_instrumented():
    src = inspect.getsource(D._vb23_pseudo_proc)
    edits = [
        ("def _vb23_pseudo_proc(", "def _vb23_pseudo_proc_instr("),
        ("    reasons = collections.Counter()\n",
         "    reasons = collections.Counter()\n    stmt_records = []\n"),
        ("        before = sum(reasons.values())\n",
         "        before = sum(reasons.values())\n"
         "        _before_reasons = dict(reasons)\n"),
        ('        off = stmt[0]["off"]\n',
         '        off = stmt[0]["off"]\n'
         "        _delta = {k: reasons[k] - _before_reasons.get(k, 0)\n"
         "                  for k in reasons\n"
         "                  if reasons[k] > _before_reasons.get(k, 0)}\n"
         '        stmt_records.append({"idx": idx, "off": off,\n'
         '                             "partial": partial, "reasons": _delta,\n'
         '                             "rendered": rendered,\n'
         '                             "tokens": [(i["token"],\n'
         '                                         i["mnemonic"] or "",\n'
         '                                         bool(i.get("family")),\n'
         '                                         list(i["operands"]))\n'
         "                                        for i in stmt]})\n"),
        ("    return lines, stats\n",
         "    return lines, stats, stmt_records\n"),
    ]
    for old, new in edits:
        assert src.count(old) == 1, (old, src.count(old))
        src = src.replace(old, new)
    ns = dict(D.__dict__)          # 命名空間副本，不動模組本體
    exec(compile(src, "<_vb23_pseudo_proc instrumented>", "exec"), ns)
    return ns["_vb23_pseudo_proc_instr"]


INSTR = build_instrumented()
ORIG = D._vb23_pseudo_proc
CTX = {"sample": None, "version": None, "records": [], "procs_checked": 0}


def wrapper(version, proc_name, insns, call_names, seg_idx=None,
            controls=None, form_name=None, name_source=None):
    lines, stats = ORIG(version, proc_name, insns, call_names,
                        seg_idx=seg_idx, controls=controls,
                        form_name=form_name, name_source=name_source)
    lines2, stats2, recs = INSTR(version, proc_name, insns, call_names,
                                 seg_idx=seg_idx, controls=controls,
                                 form_name=form_name,
                                 name_source=name_source)
    assert lines == lines2, (CTX["sample"], proc_name, "lines differ")
    assert dict(stats) == dict(stats2), (CTX["sample"], proc_name,
                                         dict(stats), dict(stats2))
    CTX["procs_checked"] += 1
    for r in recs:
        r = dict(r)
        r.update(sample=CTX["sample"], version=version, proc=proc_name,
                 seg=seg_idx)
        CTX["records"].append(r)
    return lines, stats


# ------------------------------------------------- 保守渲染分類（token 層）
# 述詞鏡射 step() 分支順序：family/unknown 先攔截、identity 前綴次之。
CONS_DESC = {
    "variant_op_placeholder":
        "Variant 運算子未定案，渲染 (a variant_op b) placeholder"
        "（VARIANT_OP_TABLE(_B)/VARIANT_TYPE_CHECK(_B)，及 VB3 VARIANT_CMP）",
    "variant_op_assumed":
        "Variant 運算子以推定渲染（VARIANT_AND→And；VB2 VARIANT_CMP→=）",
    "method_args_unknown":
        "method 呼叫引數個數未定案，渲染 obj.method_N(...)，引數全缺",
    "for_next_comment_only":
        "For/Next 只渲染註解 ' FOR_... @addr，迴圈變數/起訖/步進全缺",
    "select_comment_only":
        "Select 只渲染註解 ' Select Case，測試式不在此敘述呈現",
    "frame_cleanup_comment":
        "CALL_FRAME/CALL_FRAME_PUSH 只渲染註解 ' frame cleanup（並彈掉 object 參照）",
    "dim_silent":
        "DIM_/ARRAY_BOUNDS/INIT_LOCAL 靜默丟棄，宣告不渲染",
    "adj_sp_frame":
        "ADJ_SP 以 frame_space 佔位/彈堆疊，frame 調整語意未還原",
    "bool_cmp_direction_inferred":
        "BOOL_CMP 方向（>= / >）為 handler jcc 推定，非定案",
    "prop_idx_index_dropped":
        "GET_PROP_IDX/SET_PROP_IDX 只推描述子名，索引運算式被丟棄",
    "prop_identity_name":
        "屬性 get/set/resolve 渲染 prop_xx 身分名，真屬性名未還原",
    "coercion_dropped":
        "型別轉換 token（COERCE_DISPATCH/INT_TO_/SINGLE_TO_/"
        "VARIANT_DISPATCH）靜默丟棄，轉換語意缺漏",
    "type_info_dropped":
        "TYPE_DESC/PUSH_TYPE 型別資訊靜默丟棄",
    "arg_ref_rendering":
        "引數框渲染 arg_ref(...) / arg_ref_N，非原引數寫法",
    "push_frame_words":
        "PUSH_FRAME_WORDS 渲染 frame_words 佔位",
    "push_zero_kind_dropped":
        "PUSH_0B/PUSH_0C 皆渲染 0，kind 差異丟棄",
    "array_dim_defaulted":
        "陣列存取維度 operand 缺失或 >8，預設 1 維彈索引",
    "if_goto_structure":
        "If 渲染 If (cond) = False Then GoTo @addr，區塊結構未還原",
    "goto_rendering":
        "BRANCH 渲染 GoTo @addr，結構化控制流未還原",
    "store_local_variant_identity":
        "STORE_LOCAL_VARIANT 渲染 local_variant_N 身分名",
}


def cons_token_categories(version, tok, m, family, ops):
    if family or not m:
        return []                       # 走 partial 分支，非保守渲染
    if m.startswith(D._VB23_IDENTITY_PREFIX):
        if m.startswith(("COERCE_DISPATCH", "INT_TO_", "SINGLE_TO_",
                         "VARIANT_DISPATCH")):
            return ["coercion_dropped"]
        if m.startswith(("TYPE_DESC", "PUSH_TYPE")):
            return ["type_info_dropped"]
        return []
    cats = []
    if m == "PUSH_FRAME_WORDS":
        cats.append("push_frame_words")
    elif m in ("PUSH_0B", "PUSH_0C"):
        cats.append("push_zero_kind_dropped")
    elif tok in D._VB23_ARRAY_LOAD_TOKENS or tok in D._VB23_ARRAY_STORE_TOKENS \
            or m in ("LOAD_ARRAY_ELEM_B", "LOAD_ARRAY_ELEM_C",
                     "LOAD_ARRAY_ELEM_D", "LOAD_ARRAY_ELEM_VARIANT",
                     "LOAD_ARRAY_ELEM_ADDR", "LOAD_ARRAY_ELEM_RT",
                     "LOAD_ARRAY_ELEM_RT_B") or m.startswith("STORE_ARRAY"):
        if not ops or ops[0] > 8:
            cats.append("array_dim_defaulted")
    elif m in ("GET_PROP_IDX", "SET_PROP_IDX"):
        cats.append("prop_idx_index_dropped")
    elif m == "LOAD_LOCAL_VARIANT_ADDR":
        cats.append("arg_ref_rendering")
    elif m in D._VB23_PROP_GET or m in D._VB23_PROP_SET \
            or m in D._VB23_PROP_RESOLVE:
        cats.append("prop_identity_name")
    elif m == "STORE_LOCAL_ADDR":
        cats.append("arg_ref_rendering")
    elif m == "STORE_LOCAL_VARIANT" and len(ops) >= 2:
        cats.append("store_local_variant_identity")
    elif m.startswith("BOOL_CMP"):
        cats.append("bool_cmp_direction_inferred")
    elif m in ("VARIANT_CMP", "VARIANT_AND", "VARIANT_OP_TABLE",
               "VARIANT_OP_TABLE_B", "VARIANT_TYPE_CHECK",
               "VARIANT_TYPE_CHECK_B"):
        if m == "VARIANT_AND" or (m == "VARIANT_CMP" and version == 2):
            cats.append("variant_op_assumed")
        else:
            cats.append("variant_op_placeholder")
    elif m.startswith(("FOR", "NEXT")):
        cats.append("for_next_comment_only")
    elif m.startswith("SELECT"):
        cats.append("select_comment_only")
    elif m.startswith(("DIM_", "ARRAY_BOUNDS", "INIT_LOCAL")):
        cats.append("dim_silent")
    elif m.startswith("ADJ_SP"):
        cats.append("adj_sp_frame")
    elif m.startswith("CALL_FRAME"):
        cats.append("frame_cleanup_comment")
    elif m.startswith(("CALL_RECORD", "CALL_METHOD", "CALL_DESC")):
        cats.append("method_args_unknown")
    elif m.startswith(("IF_FALSE", "IF_BRANCH", "CASE_BRANCH",
                       "BRANCH_TYPED")):
        cats.append("if_goto_structure")
    elif m.startswith("BRANCH"):
        cats.append("goto_rendering")
    return cats


# ------------------------------------------------ 保守渲染分類（rendered 層）
RENDERED_PATTERNS = {
    "variant_op_placeholder": r"\bvariant_op\b",
    "method_args_unknown": r"\.method_\d+\(\.\.\.\)",
    "explicit_fallback_ellipsis": r"(?<![\w.])[a-z][a-z0-9_]*\(\.\.\.\)",
    "for_next_comment_only": r"(?:^|: )' (?:FOR|NEXT)",
    "select_comment_only": r"(?:^|: )' Select Case",
    "frame_cleanup_comment": r"(?:^|: )' frame cleanup",
    "empty_no_expr": r"^' （無運算式/宣告清理）$",
    "if_goto_structure": r"(?:^|: )If \(.*\) = False Then GoTo @",
    "goto_rendering": r"(?:^|: )GoTo @",
    "arg_ref_rendering": r"\barg_ref\b|\barg_ref_\d+\b",
    "frame_placeholder": r"\bframe_words\b|\bframe_space\b",
    "prop_identity_name": r"\bprop_[0-9a-f]{2}\b",
    "desc_identity_name":
        r"\b(?:var_seg\d+_[0-9a-f]{4}|ctl_\d+|local_[0-9a-f]{4}|"
        r"global_[0-9a-f]{4}|desc_[0-9a-f]{4}|special_[0-9a-f]{4}|"
        r"local_variant_\d+)\b",
    "question_mark_placeholder": r"(?<![\w?])\?(?![\w?])",
    "unresolved_call_name": r"\b(?:indirect_call|call_desc_)",
}
RENDERED_RE = {k: re.compile(v) for k, v in RENDERED_PATTERNS.items()}


def reason_group(reason):
    if reason.startswith("explicit:"):
        return "explicit（合計）"
    if reason.startswith("underflow:"):
        return "underflow（合計）"
    return reason


# ------------------------------------------------------------------ 聚合
def aggregate(records):
    """records: 同一組（VB2/VB3/ALL）的敘述記錄。"""
    g = {
        "statements": len(records),
        "restored": sum(1 for r in records if not r["partial"]),
        "partial": sum(1 for r in records if r["partial"]),
        "partial_without_reasons": sum(
            1 for r in records if r["partial"] and not r["reasons"]),
        "restored_with_reasons": sum(
            1 for r in records if not r["partial"] and r["reasons"]),
        "reasons": {},
        "reason_groups": {},
        "combos": collections.Counter(),
        "cons_token": {cat: {"token_events": 0, "stmt_with": 0,
                             "stmt_restored": 0, "stmt_partial": 0}
                       for cat in CONS_DESC},
        "cons_rendered": {},
        "family_by_mnemonic": collections.Counter(),
        "unknown_by_token": collections.Counter(),
        "family_token_in_partial": 0,
        "unknown_token_in_partial": 0,
        "prefix_mnemonics": collections.Counter(),
        "carryover": collections.Counter(),
        "partial_kind_count": collections.Counter(),
        "group_cooccurrence": collections.Counter(),
    }
    for r in records:
        delta = r["reasons"]
        if delta:
            g["combos"][" + ".join(sorted(delta))] += 1
            g["partial_kind_count"][len(delta)] += 1
            grps = sorted({reason_group(x) for x in delta})
            for i, a in enumerate(grps):
                for b in grps[i:]:
                    g["group_cooccurrence"][f"{a} × {b}"] += 1
        for reason, cnt in delta.items():
            e = g["reasons"].setdefault(
                reason, {"token_events": 0, "stmt_with": 0, "stmt_sole": 0})
            e["token_events"] += cnt
            e["stmt_with"] += 1
            if len(delta) == 1:
                e["stmt_sole"] += 1
            ge = g["reason_groups"].setdefault(
                reason_group(reason),
                {"token_events": 0, "stmt_with": 0, "stmt_sole": 0})
            ge["token_events"] += cnt
            # 群組 stmt_with/sole 以敘述為單位，迴圈外另計（見下）
        for grp in {reason_group(x) for x in delta}:
            g["reason_groups"][grp]["stmt_with"] += 1
            if {reason_group(x) for x in delta} == {grp}:
                g["reason_groups"][grp]["stmt_sole"] += 1
        # token 層保守渲染 + family/unknown 明細
        cats_in_stmt = set()
        for tok, m, family, ops in r["tokens"]:
            if m.startswith(("FOR", "NEXT", "SELECT", "CALL_", "DIM_")):
                g["prefix_mnemonics"][m] += 1
            if family:
                g["family_by_mnemonic"][m or "(空)"] += 1
                if r["partial"]:
                    g["family_token_in_partial"] += 1
            elif not m:
                g["unknown_by_token"][f"0x{tok:04x}"] += 1
                if r["partial"]:
                    g["unknown_token_in_partial"] += 1
            for cat in cons_token_categories(r["version"], tok, m,
                                             family, ops):
                e = g["cons_token"].setdefault(
                    cat, {"token_events": 0, "stmt_with": 0,
                          "stmt_restored": 0, "stmt_partial": 0})
                e["token_events"] += 1
                cats_in_stmt.add(cat)
        for cat in cats_in_stmt:
            e = g["cons_token"][cat]
            e["stmt_with"] += 1
            e["stmt_partial" if r["partial"] else "stmt_restored"] += 1
        # rendered 層
        for cat, rx in RENDERED_RE.items():
            hits = len(rx.findall(r["rendered"]))
            if hits:
                e = g["cons_rendered"].setdefault(
                    cat, {"occurrences": 0, "stmt_with": 0,
                          "stmt_restored": 0, "stmt_partial": 0})
                e["occurrences"] += hits
                e["stmt_with"] += 1
                e["stmt_partial" if r["partial"] else "stmt_restored"] += 1
        # 跨敘述攜帶：rendered 含 placeholder 但本敘述無對應 token
        if "variant_op" in r["rendered"] and \
                "variant_op_placeholder" not in cats_in_stmt:
            g["carryover"]["variant_op_rendered_without_token_in_stmt"] += 1
        if re.search(r"\.method_\d+\(\.\.\.\)", r["rendered"]) and \
                "method_args_unknown" not in cats_in_stmt:
            g["carryover"]["method_rendered_without_token_in_stmt"] += 1
    # 排序 + 百分比
    for table in (g["reasons"], g["reason_groups"]):
        for e in table.values():
            e["stmt_with_pct_of_partial"] = round(
                100.0 * e["stmt_with"] / g["partial"], 2) if g["partial"] else 0
            e["sole_gain_pp_of_statements"] = round(
                100.0 * e["stmt_sole"] / g["statements"], 2) \
                if g["statements"] else 0
    g["reasons"] = dict(sorted(g["reasons"].items(),
                               key=lambda kv: (-kv[1]["stmt_with"],
                                               -kv[1]["token_events"],
                                               kv[0])))
    g["reason_groups"] = dict(sorted(
        g["reason_groups"].items(),
        key=lambda kv: (-kv[1]["stmt_with"], kv[0])))
    g["combos"] = dict(g["combos"].most_common(25))
    g["cons_token"] = dict(sorted(
        g["cons_token"].items(),
        key=lambda kv: (-kv[1]["stmt_restored"], -kv[1]["stmt_with"])))
    g["cons_rendered"] = dict(sorted(
        g["cons_rendered"].items(),
        key=lambda kv: (-kv[1]["stmt_restored"], -kv[1]["stmt_with"])))
    g["family_by_mnemonic"] = dict(g["family_by_mnemonic"].most_common())
    g["unknown_by_token"] = dict(g["unknown_by_token"].most_common())
    g["prefix_mnemonics"] = dict(sorted(g["prefix_mnemonics"].items()))
    g["carryover"] = dict(g["carryover"])
    g["partial_kind_count"] = {str(k): v for k, v in
                               sorted(g["partial_kind_count"].items())}
    g["group_cooccurrence"] = dict(
        g["group_cooccurrence"].most_common())
    g["restored_pct"] = round(100.0 * g["restored"] / g["statements"], 2) \
        if g["statements"] else 0
    return g


def examples(records, key_fn, limit=3):
    out = {}
    for r in records:
        for key in key_fn(r):
            lst = out.setdefault(key, [])
            if len(lst) < limit:
                lst.append({"sample": r["sample"], "proc": r["proc"],
                            "seg": r["seg"], "off": hex(r["off"]),
                            "partial": r["partial"],
                            "reasons": r["reasons"],
                            "rendered": r["rendered"][:160]})
    return out


# ------------------------------------------------------------------ 主流程
def main():
    decoder_path = os.path.join(DECODER_DIR, "vb1_decoder.py")
    hash_before = sha256(decoder_path)
    D._vb23_pseudo_proc = wrapper
    per_sample = []
    all_records = []
    try:
        for rel, ver, exp_restored, exp_stmts, origin in SAMPLES:
            exe = os.path.join(DECODER_DIR, rel)
            assert os.path.exists(exe), exe
            CTX.update(sample=os.path.basename(exe), version=ver,
                       records=[], procs_checked=0)
            result = D.analyze(exe, RT[ver])
            totals = result["totals"]
            recs = CTX["records"]
            stmts = len(recs)
            restored = sum(1 for r in recs if not r["partial"])
            # 驗證 1：與 analyze() totals 一致
            assert stmts == totals["pseudo_statements"], \
                (rel, stmts, totals["pseudo_statements"])
            assert restored == totals["pseudo_restored"], \
                (rel, restored, totals["pseudo_restored"])
            assert result["vb_version"] == ver, (rel, result["vb_version"])
            # 驗證 2：與第七輪公布數字一致
            assert (restored, stmts) == (exp_restored, exp_stmts), \
                (rel, restored, stmts, exp_restored, exp_stmts)
            per_sample.append({
                "exe": rel, "name": os.path.basename(exe), "version": ver,
                "origin": origin, "sha256": sha256(exe),
                "size": os.path.getsize(exe),
                "procs_checked": CTX["procs_checked"],
                "statements": stmts, "restored": restored,
                "partial": stmts - restored,
                "restored_pct": round(100.0 * restored / stmts, 2),
                "else_markers": totals.get("pseudo_else_markers"),
                "analyze_match": True, "v7_match": True,
            })
            all_records.extend(recs)
            print(f"{os.path.basename(exe):14s} VB{ver} {origin:5s} "
                  f"restored {restored}/{stmts} "
                  f"({100.0*restored/stmts:.1f}%) procs={CTX['procs_checked']}")
    finally:
        D._vb23_pseudo_proc = ORIG
    hash_after = sha256(decoder_path)
    assert hash_before == hash_after

    groups = {
        "VB2": aggregate([r for r in all_records if r["version"] == 2]),
        "VB3": aggregate([r for r in all_records if r["version"] == 3]),
        "ALL": aggregate(all_records),
    }
    known = [s for s in per_sample if s["origin"] == "known"]
    stats = {
        "meta": {
            "task": "第八輪研究A partial 分類盤點",
            "decoder": "vb1_decoder.py", "decoder_sha256": hash_before,
            "decoder_unchanged": hash_before == hash_after,
            "runtimes": {f"VB{v}": {"path": os.path.relpath(p, DECODER_DIR),
                                    "sha256": sha256(p)}
                         for v, p in RT.items()},
            "samples": len(per_sample),
            "validation": {
                "per_proc_lines_stats_identical": True,
                "per_sample_analyze_totals_match": True,
                "per_sample_v7_published_match": True,
                "known16_subtotal": {
                    "VB2": [sum(s["restored"] for s in known
                                if s["version"] == 2),
                            sum(s["statements"] for s in known
                                if s["version"] == 2)],
                    "VB3": [sum(s["restored"] for s in known
                                if s["version"] == 3),
                            sum(s["statements"] for s in known
                                if s["version"] == 3)],
                },
            },
            "definitions": {
                "stmt_with": "含該根因的 partial 敘述數",
                "stmt_sole": "根因種類恰只有該一種的敘述數"
                             "（修好後至多直接轉 restored 的上界）",
                "token_events": "reasons delta 計數總和；underflow 為"
                                " pop 失敗次數，其餘為 token 事件",
                "cons_token": "含觸發保守分支 token 的敘述數"
                              "（family/unknown 先攔截者不計）",
                "cons_rendered": "渲染文字含標記的敘述數"
                                 "（含跨敘述堆疊攜帶）",
            },
            "cons_descriptions": CONS_DESC,
        },
        "per_sample": per_sample,
        "groups": groups,
        "examples_reasons": examples(all_records,
                                     lambda r: list(r["reasons"])),
        "examples_cons_restored": examples(
            [r for r in all_records if not r["partial"]],
            lambda r: [c for tok, m, fam, ops in r["tokens"]
                       for c in cons_token_categories(r["version"], tok,
                                                      m, fam, ops)]),
    }
    with open(os.path.join(HERE, "stats.json"), "w", encoding="utf-8") as f:
        json.dump(stats, f, ensure_ascii=False, indent=1)
    write_report(stats)
    print(json.dumps({k: (v["restored"], v["statements"], v["partial"])
                      for k, v in groups.items()}, ensure_ascii=False))
    print("top reasons ALL:")
    for reason, e in list(groups["ALL"]["reasons"].items())[:15]:
        print(f"  {reason:36s} with={e['stmt_with']:6d} "
              f"sole={e['stmt_sole']:6d} events={e['token_events']:6d}")


# ------------------------------------------------------------------ 報告
def _reason_table(reasons, limit=None):
    rows = ["| # | 根因 | 含根因敘述 | 佔 partial | 唯一根因敘述 | "
            "token/事件次數 | 唯一全修增益(pp) |",
            "|---:|---|---:|---:|---:|---:|---:|"]
    items = list(reasons.items())[:limit]
    for i, (reason, e) in enumerate(items, 1):
        rows.append(f"| {i} | `{reason}` | {e['stmt_with']:,} | "
                    f"{e['stmt_with_pct_of_partial']:.1f}% | "
                    f"{e['stmt_sole']:,} | {e['token_events']:,} | "
                    f"+{e['sole_gain_pp_of_statements']:.2f} |")
    return rows


def write_report(stats):
    g = stats["groups"]
    L = []
    L.append("# 第八輪研究A：VB2/VB3 partial 敘述根因分類盤點")
    L.append("")
    L.append("只研究、不改 `vb1_decoder.py` 本體；樣本/runtime 只靜態分析、"
             "絕不執行。產出：`partial_stats.py`（本報告與 `stats.json` "
             "皆由其產生，可重跑）。")
    L.append("")
    L.append("## 方法與驗證")
    L.append("")
    L.append("- `_vb23_pseudo_proc` 的 `reasons` Counter 未匯出：以 "
             "`inspect.getsource` 複製函式原始碼，四處最小注入"
             "（改名、新增 `stmt_records`、敘述前快照 `reasons`、"
             "敘述後記錄 delta/token/rendered 並回傳），每處注入點 "
             "assert 恰出現 1 次；注入版在模組命名空間副本中 exec。")
    L.append("- monkeypatch 包裝器對**每個程序**同時跑原函式與注入版，"
             "assert `lines` 與 `stats` 全等（20 支共 "
             f"{sum(s['procs_checked'] for s in stats['per_sample'])} "
             "個程序全過）。")
    L.append("- 逐支 assert：注入版彙總 statements/restored = `analyze()` "
             "totals 的 `pseudo_statements`/`pseudo_restored`，且 = "
             "第七輪公布數字（16 支 `work_v7/stats_v7.json` + 盲測 4 支 "
             "`work_v7/blind/results.json`，含未登記 `test_samples` 的 "
             "CLOCKSOL）。20/20 一致。")
    k = stats["meta"]["validation"]["known16_subtotal"]
    L.append(f"- 已知 16 支小計複核：VB2 {k['VB2'][0]:,}/{k['VB2'][1]:,}、"
             f"VB3 {k['VB3'][0]:,}/{k['VB3'][1]:,}，與背景數字"
             "（4917/6949、14799/19051）相同；加盲測 4 支後見下表。")
    L.append(f"- `vb1_decoder.py` SHA-256 `{stats['meta']['decoder_sha256']}`"
             "，跑前跑後相同（本體未改）。")
    L.append("- 口徑：敘述 = BOS 切分、meaningful 過濾後保留者"
             "（Else/End If 標記行不計）；`含根因敘述` = delta 含該根因；"
             "`唯一根因敘述` = delta 根因種類恰一種（修好至多直接轉 "
             "restored 的上界）；`token/事件次數` = delta 計數總和"
             "（underflow 為 pop 失敗次數，其餘為 token 事件）。")
    L.append("")
    L.append("## 總覽（20 支）")
    L.append("")
    L.append("| 樣本 | 版 | 來源 | restored | statements | partial | "
             "restored% | 程序 |")
    L.append("|---|---|---|---:|---:|---:|---:|---:|")
    for s in stats["per_sample"]:
        L.append(f"| {s['name']} | VB{s['version']} | {s['origin']} | "
                 f"{s['restored']:,} | {s['statements']:,} | "
                 f"{s['partial']:,} | {s['restored_pct']:.1f}% | "
                 f"{s['procs_checked']} |")
    for name in ("VB2", "VB3", "ALL"):
        v = g[name]
        L.append(f"| **{name} 合計** | | | **{v['restored']:,}** | "
                 f"**{v['statements']:,}** | **{v['partial']:,}** | "
                 f"**{v['restored_pct']:.1f}%** | |")
    L.append("")
    L.append("## 「無 reasons 但 partial」不可能——確認")
    L.append("")
    L.append("原碼 `partial = sum(reasons.values()) > before`，partial "
             "與「本敘述 reasons 有增量」同義，結構上不可能無 reasons "
             "而 partial。實測 20 支："
             f"partial 且 delta 空 = {g['ALL']['partial_without_reasons']}、"
             f"restored 且 delta 非空 = {g['ALL']['restored_with_reasons']}，"
             "與定義一致。")
    L.append("")
    L.append("## 根因群組（合計，依含根因敘述排序）")
    L.append("")
    L.extend(_reason_table(g["ALL"]["reason_groups"]))
    L.append("")
    L.append("註：群組 `stmt_with` 以敘述為單位去重（同敘述多個 explicit "
             "只計 1）；群組間重疊（同敘述可含多群組），合計大於 partial。")
    possible_uf = ["array_idx", "array_val", "string_store", "prop_resolve",
                   "prop_get", "prop_set_target", "prop_set_val",
                   "arg_store", "store_variant", "store", "binop", "neg",
                   "abs", "bool_cmp", "fbinop", "method_obj", "if_cond",
                   "case_test", "variant_op", "adj_sp"]
    missing_uf = [w for w in possible_uf
                  if f"underflow:{w}" not in g["ALL"]["reasons"]]
    L.append("原碼 `pop(why)` 可能的 underflow why 中，20 支未發生者："
             + "、".join(f"`underflow:{w}`" for w in missing_uf)
             + "（其餘 why 見明細表，逐項全列）。")
    L.append("")
    for name in ("ALL", "VB2", "VB3"):
        v = g[name]
        L.append(f"## 根因明細 {name}（partial {v['partial']:,} / "
                 f"statements {v['statements']:,}，依含根因敘述排序）")
        L.append("")
        limit = None if name == "ALL" else 30
        L.extend(_reason_table(v["reasons"], limit))
        if limit and len(v["reasons"]) > limit:
            L.append("")
            L.append(f"（{name} 共 {len(v['reasons'])} 種根因，"
                     "完整明細見 `stats.json`；ALL 表為全量。）")
        L.append("")
    L.append("## 根因組合 Top 25（合計）")
    L.append("")
    L.append("| 組合 | 敘述數 |")
    L.append("|---|---:|")
    for combo, cnt in g["ALL"]["combos"].items():
        L.append(f"| `{combo}` | {cnt:,} |")
    L.append("")
    for name in ("VB2", "VB3", "ALL"):
        kc = g[name]["partial_kind_count"]
        dist = "、".join(f"{k} 種×{v:,}" for k, v in kc.items())
        L.append(f"- {name} partial 敘述的根因種類數分布：{dist}。")
    L.append("")
    L.append("群組共現（同敘述同時含兩群組；對角線 = 該群組含根因敘述數）：")
    L.append("")
    for name in ("VB2", "VB3", "ALL"):
        co = {k: v for k, v in g[name]["group_cooccurrence"].items()
              if k.split(" × ")[0] != k.split(" × ")[1]}
        top = "；".join(f"`{k}` {v:,}" for k, v in list(co.items())[:8])
        L.append(f"- {name}：{top}")
    L.append("")
    L.append("## family / unknown 明細（token 層）")
    L.append("")
    for name in ("VB2", "VB3", "ALL"):
        v = g[name]
        fam = ", ".join(f"`{m}`×{c:,}"
                        for m, c in list(v["family_by_mnemonic"].items())[:15])
        unk = ", ".join(f"`{t}`×{c:,}"
                        for t, c in list(v["unknown_by_token"].items())[:15])
        L.append(f"- **{name}** family token（保留敘述內）"
                 f" {sum(v['family_by_mnemonic'].values()):,}：{fam or '無'}")
        L.append(f"- **{name}** unknown token（保留敘述內）"
                 f" {sum(v['unknown_by_token'].values()):,}：{unk or '無'}")
    L.append("")
    L.append("註：family/unknown token 若落在被 meaningful 過濾掉的敘述"
             "（純清理/標記）不計入上表；reasons 的 family/unknown "
             "事件數只計保留敘述，與上表 token 數應相等（見 stats.json "
             "`family_token_in_partial`/`unknown_token_in_partial`）。")
    L.append("")
    L.append("## 保守渲染盤點（不計 partial、語意缺漏但計 restored）")
    L.append("")
    L.append("### token 層（含觸發 token 的敘述；family/unknown 先攔截者不計）")
    L.append("")
    for name in ("ALL", "VB2", "VB3"):
        v = g[name]
        L.append(f"#### {name}（restored {v['restored']:,}）")
        L.append("")
        L.append("| 類別 | restored 敘述 | 佔 restored | partial 敘述 | "
                 "token 次數 | 說明 |")
        L.append("|---|---:|---:|---:|---:|---|")
        for cat, e in v["cons_token"].items():
            pct = 100.0 * e["stmt_restored"] / v["restored"] \
                if v["restored"] else 0
            L.append(f"| `{cat}` | {e['stmt_restored']:,} | {pct:.1f}% | "
                     f"{e['stmt_partial']:,} | {e['token_events']:,} | "
                     f"{CONS_DESC.get(cat, '')} |")
        L.append("")
    L.append("### rendered 層（渲染文字含標記，含跨敘述堆疊攜帶）")
    L.append("")
    for name in ("ALL", "VB2", "VB3"):
        v = g[name]
        L.append(f"#### {name}")
        L.append("")
        L.append("| 標記 | restored 敘述 | partial 敘述 | 出現次數 |")
        L.append("|---|---:|---:|---:|")
        for cat, e in v["cons_rendered"].items():
            L.append(f"| `{cat}` | {e['stmt_restored']:,} | "
                     f"{e['stmt_partial']:,} | {e['occurrences']:,} |")
        L.append("")
    co = g["ALL"]["carryover"]
    L.append(f"跨敘述攜帶（rendered 含 placeholder 但本敘述無對應 token）："
             f"variant_op {co.get('variant_op_rendered_without_token_in_stmt', 0):,} 敘述、"
             f"method {co.get('method_rendered_without_token_in_stmt', 0):,} 敘述"
             "——placeholder 表達式在先前敘述產生、經持久堆疊在本敘述才渲染，"
             "token 層口徑會低估讀者實際看到的缺漏，rendered 層為準。")
    L.append("")
    L.append("前綴 mnemonic 實測清單（FOR/NEXT/SELECT/CALL_/DIM_，"
             "確認保守分支實際命中的 mnemonic，無 FORMAT 之類誤傷；"
             "`CALL_PROC(_B/_C)` 走 token 呼叫分支、非 method 保守分支，"
             "`CALL_FRAME_PUSH` 與 `CALL_FRAME` 同走 frame cleanup，"
             "`CALL_METHOD_DESC`/`CALL_RECORD10`/`CALL_DESC` 走 method）：")
    L.append("")
    for name in ("VB2", "VB3"):
        items = ", ".join(f"`{m}`×{c:,}"
                          for m, c in g[name]["prefix_mnemonics"].items())
        L.append(f"- {name}：{items}")
    L.append("")
    L.append("## 解讀")
    L.append("")
    top = list(g["ALL"]["reasons"].items())[:10]
    L.append("前 10 大根因（合計，依含根因敘述）："
             + "；".join(f"`{r}` {e['stmt_with']:,}（唯一 {e['stmt_sole']:,}）"
                         for r, e in top) + "。")
    L.append("")
    vb2, vb3, allg = g["VB2"], g["VB3"], g["ALL"]
    L.append(f"- VB2 與 VB3 的 partial 主因不對稱：VB2 以 `family` 為主"
             f"（{vb2['reasons']['family']['stmt_with']:,}/"
             f"{vb2['partial']:,} = "
             f"{vb2['reasons']['family']['stmt_with_pct_of_partial']:.1f}%"
             f"，唯一 {vb2['reasons']['family']['stmt_sole']:,}），"
             f"VB3 無 family 分類、以 `unknown` 為主"
             f"（{vb3['reasons']['unknown']['stmt_with']:,}/"
             f"{vb3['partial']:,} = "
             f"{vb3['reasons']['unknown']['stmt_with_pct_of_partial']:.1f}%"
             f"，唯一 {vb3['reasons']['unknown']['stmt_sole']:,}，"
             f"涉及 {len(vb3['unknown_by_token'])} 種 unknown token）；"
             "兩版的下一步分別是 family 細分與 unknown handler 命名，"
             "不可用同一招。")
    L.append("- 多個 explicit 根因 `唯一 = 0`（如 `VARIANT_FRAME_OP`、"
             "`RUNTIME_OP_10/32/DESC84`、`ARRAY/FRAME_OP`、"
             "`RUNTIME_CALL_FRAME`、`RUNTIME_STMT`、`ARG_FRAME`）："
             "它們以固定 token 序列共現（見組合表），單修一種增益為 0，"
             "必須整段序列一起建模；排序時應看組合而非單項含根因數。")
    uf = allg["reason_groups"]["underflow（合計）"]
    L.append(f"- `underflow` 合計含 {uf['stmt_with']:,} 敘述、唯一僅 "
             f"{uf['stmt_sole']:,}：多數是與 family/unknown/explicit "
             "共現的次生症狀（前置 token 未建模、堆疊缺值），"
             "主因修好後可能自行消失或轉形，不宜單獨排優先序；"
             "`underflow:binop` 唯一 "
             f"{allg['reasons']['underflow:binop']['stmt_sole']:,} "
             "是其中較獨立的一支（範例多為 Select Case 式比較缺左值）。")
    L.append("- `唯一根因敘述` 是單一根因修好後 restored 的**上界**："
             "修好後可能暴露新的 underflow/未對應（原先被 partial "
             "回滾堆疊掩蓋），實際增益須實作後重跑本腳本驗證。")
    ct = allg["cons_token"]
    def _r(cat):
        return ct.get(cat, {}).get("stmt_restored", 0)
    L.append("- 保守渲染分三級看（restored 敘述數，token 層）："
             f"(1) 真語意缺漏：`variant_op_placeholder` {_r('variant_op_placeholder'):,}、"
             f"`method_args_unknown` {_r('method_args_unknown'):,}（全在 VB2；"
             "VB3 的 method 敘述全為 partial）、"
             f"`for_next_comment_only` {_r('for_next_comment_only'):,}、"
             f"`select_comment_only` {_r('select_comment_only'):,}、"
             f"`prop_idx_index_dropped` {_r('prop_idx_index_dropped'):,}、"
             f"`coercion_dropped` {_r('coercion_dropped'):,}、"
             f"`bool_cmp_direction_inferred` {_r('bool_cmp_direction_inferred'):,}、"
             f"`dim_silent` {_r('dim_silent'):,}、"
             f"`frame_cleanup_comment` {_r('frame_cleanup_comment'):,}；"
             f"(2) 結構未還原：`if_goto_structure` {_r('if_goto_structure'):,}、"
             f"`goto_rendering` {_r('goto_rendering'):,}；"
             f"(3) 身分名/標註省略（原名不在 exe、屬既定設計，"
             f"不應與 (1) 同等看待）：`prop_identity_name` "
             f"{_r('prop_identity_name'):,}、`type_info_dropped` "
             f"{_r('type_info_dropped'):,}，rendered 層 `desc_identity_name` "
             f"{allg['cons_rendered']['desc_identity_name']['stmt_restored']:,}。")
    L.append("- rendered 層 sanity：`explicit_fallback_ellipsis`、"
             "`question_mark_placeholder`、`unresolved_call_name` "
             "在 restored 敘述皆為 0（partial 型 placeholder 不外漏）；"
             "只有 `variant_op` 與 `method_N(...)` 兩種 placeholder "
             "會出現在計 restored 的渲染文字中。")
    L.append("- 保守渲染類別目前計 restored：若未來把其中任一類改計 "
             "partial，restored 率會依上表 `restored 敘述` 欄下降"
             "（類別間重疊，不可直接相加）；反之補齊其語意"
             "（如 variant_op 運算子表、method 引數、For 標頭）"
             "不改變現行 restored 數字，只提高真實還原度——"
             "建議另設指標追蹤，避免灌水或反灌水。")
    L.append("- 明細、每根因/保守類別的範例敘述（sample/proc/off/"
             "rendered）在 `stats.json` 的 `examples_reasons` / "
             "`examples_cons_restored`。")
    L.append("")
    with open(os.path.join(HERE, "report.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
