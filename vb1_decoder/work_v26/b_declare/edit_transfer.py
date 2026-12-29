# v26 B 路跨樣本 Declare 型別轉移（推定層，分開計數）
p = "vb1_decoder.py"
s = open(p, encoding="utf-8").read()
table = open("transfer_table.py.txt", encoding="utf-8").read().rstrip()

anchor = "\n\n\ndef analyze_vb23("
assert anchor in s
block = '''

# --- 第二十六輪 B：跨樣本同名同 DLL 型別轉移（推定層）---
# 表由 99 支 VB2/VB3 語料靜態證據彙整：同 (DLL 正規化, 函式名
# 小寫, nargs) 在 >=2 支不同樣本以呼叫端 frame/fixup/push
# 證據解出唯一逐引數型別簽名、且無任何衝突簽名者入表
# （98 條）。套用於本樣本無唯一解證據的 Declare 時計推定，
# 與本樣本證據 typed_complete 分開計數（signature_typed_
# complete 不變，另設 _transfer 欄位）；受贈者本身未解故
# 必非 donor（leave-one-out 性質）。守衛：nargs 相符、frame
# 已知時寬度和相符、本樣本部分型別/字串位置不衝突、有呼叫
# 點但無 frame/部分證據可核對者不套用。型別碼 I=Integer
# L=Long S=String A=Any(ByRef) F=Single D=Double C=Currency，
# 後綴數字為 frame 寬度；值第二項為 donor 樣本數。
_VB23_DECLARE_TRANSFER = {
''' + table + '''
}
_VB23_TRANSFER_TYPES = {"I": "Integer", "L": "Long", "S": "String",
                        "A": "Any", "F": "Single", "D": "Double",
                        "C": "Currency"}


def _vb23_declare_transfer(name, dll, nargs, frame, arg_types,
                           call_sites):
    """回 (transfer_arg_types, donors) 或 (None, 0)。"""
    if not name or not nargs:
        return None, 0
    d = (dll or "").lower()
    for suf in (".exe", ".dll", "."):
        if d.endswith(suf):
            d = d[:-len(suf)]
            break
    hit = _VB23_DECLARE_TRANSFER.get(f"{d}|{name.lower()}|{nargs}")
    if not hit:
        return None, 0
    spec, donors = hit
    parts = spec.split(",")
    if len(parts) != nargs:
        return None, 0
    widths = [int(x[1:]) for x in parts]
    if frame is not None and sum(widths) != frame:
        return None, 0
    # 本樣本部分證據一致性：已知寬度/恆字串位置不得衝突
    for i, a in enumerate(arg_types or []):
        if a.get("width") and a["width"] != widths[i]:
            return None, 0
        if a.get("string_actual") is True and parts[i][0] != "S":
            return None, 0
        if a.get("string_actual") is False and parts[i][0] == "S":
            return None, 0
    # 有呼叫點但無 frame 且無部分型別可核對：不套用
    if call_sites and frame is None and not arg_types:
        return None, 0
    out = []
    for i, x in enumerate(parts):
        t = _VB23_TRANSFER_TYPES[x[0]]
        out.append({"index": i + 1, "width": widths[i], "type": t,
                    "byval": t != "Any", "grade": "推定",
                    "kinds": [], "string_actual": t == "String",
                    "evidence": (f"跨樣本同名同 DLL 轉移"
                                 f"（{donors} 支 donor 樣本呼叫端"
                                 f"證據唯一簽名、無衝突；本樣本"
                                 f"未獨立證實，推定）")})
    return out, donors
'''
s = s.replace(anchor, block + anchor, 1)

# 套用點：arg_types 計算後、evidence 組裝前
old = '''            arg_types_evidence = (
                f"呼叫點 {call_sites} 處、寬度唯一解 "'''
new = '''            _transfer_types, _transfer_donors = (None, 0)
            if nargs is not None and \\
                    not arg_stats["typed_complete"]:
                _transfer_types, _transfer_donors = \\
                    _vb23_declare_transfer(
                        fn["name"], dll_name, nargs, frame,
                        arg_types, call_sites)
            arg_types_evidence = (
                f"呼叫點 {call_sites} 處、寬度唯一解 "'''
assert old in s; s = s.replace(old, new, 1)

# 簽名渲染優先本樣本型別，缺者用轉移型別
old = '''                def _arg_render(k):
                    if k < len(arg_types) and arg_types[k]["type"]:
                        a = arg_types[k]
                        mode = "ByVal " if a["byval"] else "ByRef "
                        return f"{mode}arg{k + 1} As {a['type']}"
                    return f"arg{k + 1} As Any"'''
new = '''                def _arg_render(k):
                    _src = arg_types
                    if not (k < len(_src) and _src[k]["type"]) \\
                            and _transfer_types:
                        _src = _transfer_types
                    if k < len(_src) and _src[k]["type"]:
                        a = _src[k]
                        mode = "ByVal " if a["byval"] else "ByRef "
                        return f"{mode}arg{k + 1} As {a['type']}"
                    return f"arg{k + 1} As Any"'''
assert old in s; s = s.replace(old, new, 1)

# evidence 揭露轉移
old = '''                    + (f"；frame={frame}B" if frame is not None else "")'''
new = '''                    + (f"；逐引數型別跨樣本轉移推定"
                       f"（{_transfer_donors} 支 donor，"
                       f"本樣本未獨立證實）"
                       if _transfer_types else "")
                    + (f"；frame={frame}B" if frame is not None else "")'''
assert old in s; s = s.replace(old, new, 1)

# declares 欄位
old = '''                "signature_typed_complete_strict":
                    bool(complete
                         and arg_stats["typed_complete_strict"]),'''
new = '''                "signature_typed_complete_strict":
                    bool(complete
                         and arg_stats["typed_complete_strict"]),
                # 第二十六輪 B：跨樣本轉移推定（分開計數）
                "arg_types_transfer": _transfer_types or [],
                "signature_typed_complete_transfer":
                    bool(_transfer_types),
                "transfer_donors": _transfer_donors,'''
assert old in s; s = s.replace(old, new, 1)

# totals
old = '''    total["declare_partially_typed"] = sum('''
new = '''    total["declare_typed_complete_transfer"] = sum(
        1 for d in declares
        if d.get("signature_typed_complete_transfer"))
    total["declare_typed_complete_with_transfer"] = sum(
        1 for d in declares
        if d.get("signature_typed_complete")
        or d.get("signature_typed_complete_transfer"))
    total["declare_partially_typed"] = sum('''
assert old in s; s = s.replace(old, new, 1)
open(p, "w", encoding="utf-8").write(s)
print("transfer edits ok")
