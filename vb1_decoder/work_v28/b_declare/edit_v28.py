# v28 B 路編輯腳本：把 gen_transfer_v28.py 產生的表整合進 vb1_decoder.py 副本
import re
src = open("vb1_decoder.py", encoding="utf-8").read()
table = open("transfer_table_v28.py.txt", encoding="utf-8").read()
fallback = open("transfer_fallback_v28.py.txt", encoding="utf-8").read()
alias = open("alias_table_v28.py.txt", encoding="utf-8").read()
argnames = open("argnames_table_v28.py.txt", encoding="utf-8").read()

# 1) 更新轉移層說明註解
src = src.replace(
"""# --- 第二十六/二十七輪 B：跨樣本同名同 DLL 型別轉移（推定層）---
# 四層來源（皆推定，與本樣本證據 typed_complete 分開計數，
# signature_typed_complete 不變，另設 _transfer 欄位）：
# A=VB2/VB3 語料 >=2 donor 樣本呼叫端 frame/fixup/push 證據
#   唯一簽名（98 條）；B=同法單 donor（86 條）；
# C=VB1 語料 Declare 記錄真型別（alias/匯出名鍵、唯一簽名，
#   249 條，VB1 記錄含逐引數型別碼/ByVal flag）；
# D=Win16 API 標準 VB 宣告（API Viewer 慣例手寫表 45 條，
#   未實測，宣告變體採標準形）。衝突鍵（同鍵多簽名 7 條，
#   如 SendMessage lParam Long/Any/String 變體）不入 A/B/C，
#   D 標準形補之並明標。守衛：nargs 相符（或 nargs 未知/
#   w12 推定與表唯一 nargs 衝突時以表推定 nargs 並明標）、
#   frame 已知時寬度和相符、本樣本部分型別/字串位置不衝突、
#   有呼叫點但無 frame 且無部分證據可核對者不套用。""",
"""# --- 第二十六/二十七/二十八輪 B：跨樣本同名同 DLL 型別轉移（推定層）---
# 四層來源（皆推定，與本樣本證據 typed_complete 分開計數，
# signature_typed_complete 不變，另設 _transfer 欄位）：
# A=VB2/VB3 語料 >=2 donor 樣本呼叫端 frame/fixup/push 證據
#   唯一簽名（v28 106 條，含零引數 donor）；B=同法單 donor
#   （102 條）；C=VB1 語料 Declare 記錄真型別（alias/匯出名
#   鍵、唯一簽名，244 條，VB1 記錄含逐引數型別碼/ByVal
#   flag）；D=Win16 API 標準 VB 宣告（API Viewer 慣例手寫表
#   v28 擴至 415 條入表，未實測，宣告變體採標準形；與
#   A/B/C 同鍵標準形不同者入 fallback 表 2 條，主表守衛
#   衝突時才試）。衝突鍵（同鍵多簽名 7 條，如 SendMessage
#   lParam Long/Any/String 變體）不入 A/B/C，D 標準形補之
#   並明標。守衛：nargs 相符（或 nargs 未知/w12 推定與表
#   唯一 nargs 衝突時以表推定 nargs 並明標；多 nargs 候選
#   且無呼叫點證據時依 D>A>C>B 唯一優先者推定）、frame
#   已知時寬度和相符、本樣本部分型別/字串位置不衝突、
#   有呼叫點但無 frame 且無部分證據可核對者不套用。""")

# 2) 換表
pat = re.compile(r"_VB23_DECLARE_TRANSFER = \{\n.*?\n\}\n", re.S)
assert len(pat.findall(src)) == 1
new_block = ("_VB23_DECLARE_TRANSFER = {\n" + table + "}\n"
             "# 第二十八輪 B：D 標準形 fallback（同鍵 A/B/C 變體\n"
             "# 守衛衝突時才試，來源仍標 D 推定）\n"
             "_VB23_DECLARE_TRANSFER_FALLBACK = {\n" + fallback + "}\n"
             "# 第二十八輪 B：VB1 donor Alias 推定表\n"
             "# (dll|匯出名)->唯一 VB 端名（36 條，推定；VB2/VB3\n"
             "# 格式未存 Alias，本表僅供 alias_inferred_vb_name）\n"
             "_VB23_DECLARE_ALIAS_INFERRED = {\n" + alias + "}\n"
             "# 第二十八輪 B：VB1 donor 引數名表\n"
             "# (dll|匯出名|nargs)->唯一引數名列（268 條，推定）\n"
             "_VB23_DECLARE_ARGNAMES_INFERRED = {\n" + argnames + "}\n")
src = pat.sub(lambda m: new_block, src, count=1)

# 3) transfer 函式：多候選優先 + fallback
old = '''    d = _vb23_declare_norm_dll(dll)
    hit = None
    if nargs is not None:
        hit = _VB23_DECLARE_TRANSFER.get(f"{d}|{name.lower()}|{nargs}")
    if hit is None:
        # 以 (DLL, 名) 查唯一 nargs 條目（nargs 未知/w12 誤判）
        cands = [(k, v) for k, v in _VB23_DECLARE_TRANSFER.items()
                 if k.rsplit("|", 1)[0] == f"{d}|{name.lower()}"]
        if len(cands) != 1:
            return None, 0, None, None
        k, hit = cands[0]
        table_nargs = int(k.rsplit("|", 1)[1])
        if call_sites and nargs is not None:
            # 有呼叫點證實 nargs 與表衝突：不套用（宣告變體）
            return None, 0, None, None
        nargs = table_nargs
    spec, donors, source = hit'''
new = '''    d = _vb23_declare_norm_dll(dll)
    hit = None
    if nargs is not None:
        hit = _VB23_DECLARE_TRANSFER.get(f"{d}|{name.lower()}|{nargs}")
    if hit is None:
        # 以 (DLL, 名) 查 nargs 條目（nargs 未知/w12 誤判）
        cands = [(k, v) for k, v in _VB23_DECLARE_TRANSFER.items()
                 if k.rsplit("|", 1)[0] == f"{d}|{name.lower()}"]
        if len(cands) != 1:
            # 第二十八輪 B：多 nargs 候選且無呼叫點證據時，
            # 依 D（標準形）>A（多 donor）>C（VB1 真型別）>
            # B（單 donor 變體）唯一優先者推定 nargs
            # （WinHelp D4 vs B3、SetWindowPos A7 vs B4）。
            if call_sites or not cands:
                return None, 0, None, None
            for _prio in ("D", "A", "C", "B"):
                _top = [(k, v) for k, v in cands if v[2] == _prio]
                if len(_top) == 1:
                    cands = _top
                    break
                if len(_top) > 1:
                    return None, 0, None, None
            else:
                return None, 0, None, None
        k, hit = cands[0]
        table_nargs = int(k.rsplit("|", 1)[1])
        if call_sites and nargs is not None:
            # 有呼叫點證實 nargs 與表衝突：不套用（宣告變體）
            return None, 0, None, None
        nargs = table_nargs
    # 第二十八輪 B：主表與 fallback 依序試守衛；主表變體
    # 與本樣本部分證據衝突時試 D 標準形（PostMessage
    # donor lParam String vs 本樣本 Long 實參）。
    _hits = [hit]
    _fb = _VB23_DECLARE_TRANSFER_FALLBACK.get(
        f"{d}|{name.lower()}|{nargs}")
    if _fb is not None and _fb != hit:
        _hits.append(_fb)
    for _hit in _hits:
        _out = _vb23_declare_transfer_apply(
            _hit, nargs, frame, arg_types, call_sites)
        if _out is not None:
            return _out
    return None, 0, None, None


def _vb23_declare_transfer_apply(hit, nargs, frame, arg_types,
                                 call_sites):
    spec, donors, source = hit'''
assert old in src
src = src.replace(old, new)

# apply 函式內的 return 改形（原函式尾段）
src = src.replace('''    parts = spec.split(",") if spec else []
    if len(parts) != nargs:
        return None, 0, None, None''',
'''    parts = spec.split(",") if spec else []
    if len(parts) != nargs:
        return None''')
src = src.replace('''    if frame is not None and sum(widths) != frame:
        return None, 0, None, None''',
'''    if frame is not None and sum(widths) != frame:
        return None''')
src = src.replace('''    for i, a in enumerate(arg_types or []):
        if i >= nargs:
            return None, 0, None, None
        if a.get("width") and a["width"] != widths[i]:
            return None, 0, None, None
        if a.get("string_actual") is True and parts[i][0] != "S":
            return None, 0, None, None
        if a.get("string_actual") is False and parts[i][0] == "S":
            return None, 0, None, None
    # 有呼叫點但無 frame 且無部分型別可核對：不套用
    if call_sites and frame is None and not arg_types and nargs:
        return None, 0, None, None''',
'''    for i, a in enumerate(arg_types or []):
        if i >= nargs:
            return None
        if a.get("width") and a["width"] != widths[i]:
            return None
        if a.get("string_actual") is True and parts[i][0] != "S":
            return None
        if a.get("string_actual") is False and parts[i][0] == "S":
            return None
    # 有呼叫點但無 frame 且無部分型別可核對：不套用
    if call_sites and frame is None and not arg_types and nargs:
        return None''')

# 4) declares 欄位：alias_inferred_vb_name / arg_names_inferred
old2 = '''                "alias_stored": False,'''
new2 = '''                "alias_stored": False,
                # 第二十八輪 B：Alias VB 端名推定（VB1 donor
                # 唯一對應，推定分開計；格式未存證實不變，
                # 不渲染 Alias 子句進簽名）
                "alias_inferred_vb_name":
                    _VB23_DECLARE_ALIAS_INFERRED.get(
                        f"{_vb23_declare_norm_dll(dll_name)}|"
                        f"{fn['name'].lower()}"),
                # 第二十八輪 B：引數名推定（VB1 donor 唯一
                # 引數名列，推定；簽名仍 argN 不冒充原名）
                "arg_names_inferred":
                    _VB23_DECLARE_ARGNAMES_INFERRED.get(
                        f"{_vb23_declare_norm_dll(dll_name)}|"
                        f"{fn['name'].lower()}|{nargs}")
                    if nargs is not None else None,'''
assert old2 in src
src = src.replace(old2, new2, 1)

# 5) totals 新增拆列
old3 = '''    total["declare_nargs_inferred_transfer"] = sum(
        1 for d in declares
        if d.get("nargs_inferred_transfer") is not None)'''
new3 = old3 + '''
    # 第二十八輪 B 拆列：零引數轉移 / Alias 推定 / 引數名推定
    total["declare_transfer_zeroarg"] = sum(
        1 for d in declares
        if d.get("signature_typed_complete_transfer")
        and d.get("nargs") == 0)
    total["declare_alias_inferred"] = sum(
        1 for d in declares if d.get("alias_inferred_vb_name"))
    total["declare_arg_names_inferred"] = sum(
        1 for d in declares if d.get("arg_names_inferred"))'''
assert old3 in src
src = src.replace(old3, new3, 1)

open("vb1_decoder.py", "w", encoding="utf-8").write(src)
print("edited ok")
