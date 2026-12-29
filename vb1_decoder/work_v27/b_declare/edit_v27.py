# v27 B 路 patch 套用（副本 vb1_decoder.py；不改主程式）
import re
src = open("vb1_decoder.py", encoding="utf-8").read()
def rep(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, (src.count(old), old[:80])
    src = src.replace(old, new)

# 1) tracker: cint 寬 {2,4}（SetWindowLong frame8 對照）
# tracker: COERCE_VARIANT_LONG/INT/DOUBLE（handler 證實 Variant->型別；
#    舊 tracker 只認 TO_LONG/TO_INT，COERCE_VARIANT_LONG 落入泛 COERCE 跳過，
#    IconWorks GetNearestColor variant,variant frame6 多解根因）
rep('''        if "INT_TO_LONG" in m or "TO_LONG" in m:''',
    '''        # 第二十七輪 B：COERCE_VARIANT_LONG/INT/DOUBLE handler
        # 證實 Variant->Long/Integer/Double（舊 tracker 只認
        # TO_LONG/TO_INT 而漏接，GetNearestColor 多解根因）。
        if "COERCE_VARIANT_LONG" in m:
            if stack:
                stack[-1] = "long"
            continue
        if "COERCE_VARIANT_INT" in m:
            if stack:
                stack[-1] = "cint"
            continue
        if "COERCE_VARIANT_DOUBLE" in m:
            if stack:
                stack[-1] = "double"
            continue
        if "INT_TO_LONG" in m or "TO_LONG" in m:''')

# 2) 轉移表四層 + 解碼/查表函式
table_txt = open("transfer_table_v27.py.txt", encoding="utf-8").read().rstrip()
start = src.index("# --- 第二十六輪 B：跨樣本同名同 DLL 型別轉移（推定層）---")
end = src.index("\n\n\ndef analyze_vb23(")
new_block = '''# --- 第二十六/二十七輪 B：跨樣本同名同 DLL 型別轉移（推定層）---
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
#   有呼叫點但無 frame 且無部分證據可核對者不套用。
# 型別碼 I=Integer L=Long S=String A=Any(ByRef) F=Single
# D=Double C=Currency，小寫=ByRef，U:<名>=ByRef UDT，
# 後綴數字為 frame 寬度；值=(spec, donor 樣本數, 來源層)。
_VB23_DECLARE_TRANSFER = {
''' + table_txt + '''
}
_VB23_TRANSFER_TYPES = {"I": "Integer", "L": "Long", "S": "String",
                        "A": "Any", "F": "Single", "D": "Double",
                        "C": "Currency"}
_VB23_TRANSFER_SOURCE = {
    "A": "VB2/VB3 語料多 donor 呼叫端證據轉移",
    "B": "VB2/VB3 語料單 donor 呼叫端證據轉移",
    "C": "VB1 語料 Declare 記錄真型別轉移",
    "D": "Win16 API 標準 VB 宣告對照（API Viewer 慣例，未實測）",
}


def _vb23_declare_norm_dll(dll):
    d = (dll or "").lower()
    for suf in (".exe", ".dll", ".drv", ".vbx", "."):
        if d.endswith(suf):
            d = d[:-len(suf)]
            break
    return d


def _vb23_declare_transfer(name, dll, nargs, frame, arg_types,
                           call_sites):
    """回 (transfer_arg_types, donors, source, nargs_used) 或
    (None, 0, None, None)。nargs=None 或與表唯一 nargs 衝突
    （w12 推定）時以表推定 nargs（呼叫端須明標推定）。"""
    if not name:
        return None, 0, None, None
    d = _vb23_declare_norm_dll(dll)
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
    spec, donors, source = hit
    parts = spec.split(",") if spec else []
    if len(parts) != nargs:
        return None, 0, None, None
    widths = [int(x.rsplit(":", 1)[-1][-1]) if x.startswith("U:")
              else int(x[1:]) for x in parts]
    if frame is not None and sum(widths) != frame:
        return None, 0, None, None
    # 本樣本部分證據一致性：已知寬度/恆字串位置不得衝突
    for i, a in enumerate(arg_types or []):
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
        return None, 0, None, None
    out = []
    for i, x in enumerate(parts):
        if x.startswith("U:"):
            t, byval = x[2:-1], False
        else:
            t = _VB23_TRANSFER_TYPES[x[0].upper()]
            byval = x[0].isupper() and t != "Any"
        out.append({"index": i + 1, "width": widths[i], "type": t,
                    "byval": byval, "grade": "推定",
                    "kinds": [], "string_actual": t == "String",
                    "evidence": (f"{_VB23_TRANSFER_SOURCE[source]}"
                                 f"（donor {donors} 支；本樣本"
                                 f"未獨立證實，推定）")})
    return out, donors, source, nargs
'''
src = src[:start] + new_block + src[end:]

# 3) Declare 組裝：零引數 typed 空真 + nargs 推定轉移 + Alias 證據
rep('''            _transfer_types, _transfer_donors = (None, 0)
            if nargs is not None and \\
                    not arg_stats["typed_complete"]:
                _transfer_types, _transfer_donors = \\
                    _vb23_declare_transfer(
                        fn["name"], dll_name, nargs, frame,
                        arg_types, call_sites)''',
    '''            _transfer_types, _transfer_donors = (None, 0)
            _transfer_source, _nargs_inferred = None, None
            if not arg_stats["typed_complete"]:
                (_transfer_types, _transfer_donors,
                 _transfer_source, _tn) = \\
                    _vb23_declare_transfer(
                        fn["name"], dll_name, nargs, frame,
                        arg_types, call_sites)
                if _transfer_types is not None and _tn != nargs:
                    # nargs 未知或 w12 推定與表衝突：表推定
                    # nargs（推定明標，nargs 本欄不改寫）
                    _nargs_inferred = _tn
                    nargs = _tn
                    nargs_src = (
                        "轉移表唯一 nargs 推定"
                        f"（來源層 {_transfer_source}，推定）")''')

rep('''                    + (f"；逐引數型別跨樣本轉移推定"
                       f"（{_transfer_donors} 支 donor，"
                       f"本樣本未獨立證實）"
                       if _transfer_types else "")''',
    '''                    + (f"；逐引數型別轉移推定"
                       f"（來源層 {_transfer_source}、"
                       f"donor {_transfer_donors} 支，"
                       f"本樣本未獨立證實）"
                       if _transfer_types is not None else "")''')

# 零引數：typed_complete 空真（呼叫點證實 nargs=0 者）；
# 分解欄位 signature_typed_complete_zeroarg 另計，不與
# nargs>0 逐引數證據混計（報告須拆列）。
rep('''                "signature_typed_complete":
                    bool(complete and arg_stats["typed_complete"]),
                "signature_typed_complete_strict":
                    bool(complete
                         and arg_stats["typed_complete_strict"]),
                # 第二十六輪 B：跨樣本轉移推定（分開計數）
                "arg_types_transfer": _transfer_types or [],
                "signature_typed_complete_transfer":
                    bool(_transfer_types),
                "transfer_donors": _transfer_donors,
                "alias_evidence": (
                    "池名為匯出名（強推定）；Alias VB 端名"
                    "未存於池/ext，屬未解，不捏造 Alias 子句"),''',
    '''                "signature_typed_complete":
                    bool(complete and (arg_stats["typed_complete"]
                                       or nargs == 0)),
                "signature_typed_complete_strict":
                    bool(complete
                         and (arg_stats["typed_complete_strict"]
                              or nargs == 0)),
                "signature_typed_complete_zeroarg":
                    bool(complete and nargs == 0),
                # 第二十六/二十七輪 B：轉移推定（分開計數）
                "arg_types_transfer": _transfer_types or [],
                "signature_typed_complete_transfer":
                    _transfer_types is not None,
                "transfer_donors": _transfer_donors,
                "transfer_source": _transfer_source,
                "nargs_inferred_transfer": _nargs_inferred,
                # 第二十七輪 B Alias 證據：池記錄格式
                # [len][name][link u16][00] 全語料 75 支
                # 1,707 記錄連續無間隙、非末筆尾 byte 恆 0
                # （1,632/1,632），無第二名字串欄；ext 28
                # word 中 w20/w23 為 DLL/匯出名符號偏移、
                # 其餘為常數/模組/區塊偏移，無 Alias 指標
                # 欄。池名含 _lclose 等匯出式拼法 10 筆佐證
                # 池名即匯出名。VB 端 Alias 名未存，屬格式
                # 未存（證實未存），不捏造 Alias 子句。
                "alias_stored": False,
                "alias_evidence": (
                    "池名為匯出名（強推定，_lclose 等匯出式"
                    "拼法佐證）；池記錄 [len][name][link][00] "
                    "連續無第二名欄、ext 無 Alias 指標欄，"
                    "Alias VB 端名格式未存（證實未存），"
                    "不捏造 Alias 子句"),''')

# evidence 字串 Alias 句同步
rep('''                    "池名為匯出名（單一名儲存+runtime 匯出解析"
                    "必要，強推定），Alias 的 VB 端名未存、未解"''',
    '''                    "池名為匯出名（單一名儲存+runtime 匯出解析"
                    "必要，強推定），Alias VB 端名格式未存"
                    "（池/ext 無第二名欄，證實未存）"''')

# 4) totals 新增分解計數
rep('''    total["declare_partially_typed"] = sum(''',
    '''    total["declare_typed_complete_zeroarg"] = sum(
        1 for d in declares
        if d.get("signature_typed_complete_zeroarg"))
    for _src in ("a", "b", "c", "d"):
        total[f"declare_transfer_{_src}"] = sum(
            1 for d in declares
            if d.get("transfer_source") == _src.upper())
    total["declare_nargs_inferred_transfer"] = sum(
        1 for d in declares
        if d.get("nargs_inferred_transfer") is not None)
    total["declare_partially_typed"] = sum(''')

open("vb1_decoder.py", "w", encoding="utf-8").write(src)
print("ok", len(src))
