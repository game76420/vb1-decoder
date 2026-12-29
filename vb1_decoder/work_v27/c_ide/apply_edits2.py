#!/usr/bin/env python3
"""v27-C 第二批：parse_exported_project 檢查擴項。"""
import os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vb1_decoder.py")
src = open(P, encoding="utf-8").read(); orig = src
def rep(old, new, n=1):
    global src
    c = src.count(old)
    assert c == n, f"count {c} != {n} for {old[:80]!r}"
    src = src.replace(old, new)

# 1) BAS 首行 / VBP 欄位完整 / meta 引號（接在 bas_attribute_name 迴圈後）
rep('''    forms = []
    for fname in form_files:''',
'''    # 第二十七輪 C 檢查擴項（公開格式對照；IDE 實開未測）：
    # VB6 BAS 首行 Attribute、VBP 設計器欄位齊全、
    # MAK/VBP meta 引號形式（字串欄加引號、數值欄不加）
    if is_vbp:
        for _f in bas_files:
            _bp = os.path.join(out_dir, _f)
            if os.path.isfile(_bp):
                _first = open(_bp, "rb").read().decode(
                    "latin1").splitlines()
                chk("bas_attribute_first_line", bool(_first) and
                    bool(re.match(r'Attribute VB_Name = "[^"]+"$',
                                  _first[0].strip())))
        for _k in ("Type", "IconForm", "Startup", "HelpFile",
                   "Title", "ExeName32", "Command32", "Name",
                   "HelpContextID", "CompatibleMode", "MajorVer",
                   "MinorVer", "RevisionVer", "AutoIncrementVer",
                   "ServerSupportFiles", "CompilationType",
                   "OptimizationType", "FavorPentiumPro(tm)",
                   "CodeViewDebugInfo", "NoAliasing", "BoundsCheck",
                   "OverflowCheck", "FlPointCheck", "FDIVCheck",
                   "UnroundedFP", "StartMode", "Unattended",
                   "Retained", "ThreadPerObject",
                   "MaxNumberOfThreads", "AutoRefresh"):
            chk("vbp_designer_field_" + _k, _k in meta)
    _quoted_keys = (("IconForm", "Startup", "HelpFile", "Title",
                     "ExeName32", "Command32", "Name",
                     "HelpContextID", "CompatibleMode")
                    if is_vbp else ("IconForm", "Title", "ExeName"))
    for _ln in lines:
        _km = re.match(r"([\\w()]+)=(.*)$", _ln)
        if _km and _km.group(1) in _quoted_keys:
            chk("project_meta_quoting",
                bool(re.fullmatch(r'"[^"]*"', _km.group(2).strip())))
        elif _km and _km.group(1) in ("ProjWinSize", "ProjWinShow",
                                       "MajorVer", "MinorVer",
                                       "RevisionVer",
                                       "AutoIncrementVer"):
            chk("project_meta_quoting",
                not _km.group(2).strip().startswith('"'))
    _frm_object_guids = []
    forms = []
    for fname in form_files:''')

# 2) 表單內檢查（接在 frm_attribute_known 迴圈後）
rep('''        # 第二十五輪 D：同區塊重複設計屬性、控制字元、''',
'''        # 第二十七輪 C：Shortcut token 形式（非數值）、
        # TabIndex/Index 非負、Font Weight/Size 值域、
        # VB6 Attribute 五欄順序、根類別與目標一致、
        # 同名控制項 Index 有效（全有/唯一/同類別）
        for _sm in re.finditer(r"(?m)^\\s*Shortcut\\s*=\\s*(\\S+)",
                               ftext):
            chk("frm_shortcut_token_format", bool(re.fullmatch(
                r"(\\^[A-Z]|\\+?\\^?\\{(F([1-9]|1[12])|INSERT|DEL|BKSP)\\}"
                r"|%\\{BKSP\\})", _sm.group(1))))
        for _tm in re.finditer(
                r"(?m)^\\s*(TabIndex|Index)\\s*=\\s*(-?\\d+)", ftext):
            chk("frm_" + _tm.group(1).lower() + "_nonnegative",
                int(_tm.group(2)) >= 0)
        for _wm in re.finditer(r"(?m)^\\s*Weight\\s*=\\s*(\\d+)",
                               ftext):
            chk("frm_font_weight_value",
                100 <= int(_wm.group(1)) <= 900
                and int(_wm.group(1)) % 100 == 0)
        for _zm in re.finditer(
                r"(?m)^\\s*Size\\s*=\\s*([0-9.]+)", ftext):
            chk("frm_font_size_positive", float(_zm.group(1)) > 0)
        if is_vbp:
            _attrs = re.findall(r"(?m)^Attribute (\\w+)", ftext)
            chk("frm_attribute_set_order", _attrs == [
                "VB_Name", "VB_GlobalNameSpace", "VB_Creatable",
                "VB_PredeclaredId", "VB_Exposed"])
        if parsed["root"]:
            chk("frm_root_class_target",
                parsed["root"]["class"] in
                (("VB.Form", "VB.MDIForm") if is_vbp
                 else ("Form", "MDIForm")))
            _nodes = []

            def _walk(_n):
                _nodes.append(_n)
                for _ch in _n.get("children") or []:
                    _walk(_ch)
            _walk(parsed["root"])
            _by_name = {}
            for _n in _nodes[1:]:
                if _n["class"] != "BeginProperty":
                    _by_name.setdefault(
                        _n["name"].lower(), []).append(_n)
            for _nm, _ns in _by_name.items():
                if len(_ns) > 1:
                    _idx = [_n["props"].get("Index") for _n in _ns]
                    chk("frm_dup_name_index_valid",
                        all(_i is not None for _i in _idx)
                        and len(set(_idx)) == len(_idx)
                        and len({_n["class"] for _n in _ns}) == 1)
        for _om in re.finditer(
                r'(?m)^Object = "\\{([0-9A-Fa-f-]{36})\\}', ftext):
            _frm_object_guids.append(_om.group(1).upper())
        # 第二十五輪 D：同區塊重複設計屬性、控制字元、''')

# 3) 專案層級：孤兒 FRX + FRM Object ⊆ VBP Object（total 前）
rep('''    total = sum(c["total"] for c in checks.values())
    ok = sum(c["ok"] for c in checks.values())
    return {"project_file": proj_file,''',
'''    # 第二十七輪 C：FRX 無孤兒（目錄內 .frx 皆被參照）、
    # FRM Object GUID 皆列於 VBP Object 行
    _referenced_frx = {r["frx"].lower() for f in forms
                       for r in f.get("frx_refs") or []}
    for _f in files:
        if _f.lower().endswith(".frx"):
            chk("frx_no_orphan", _f.lower() in _referenced_frx)
    _vbp_guids = {g.upper() for o in objects
                  for g in re.findall(r"\\{([0-9A-Fa-f-]{36})\\}", o)}
    for _g in _frm_object_guids:
        chk("frm_object_in_vbp", _g in _vbp_guids)
    total = sum(c["total"] for c in checks.values())
    ok = sum(c["ok"] for c in checks.values())
    return {"project_file": proj_file,''')

open(P, "w", encoding="utf-8").write(src)
print("edits2 ok, delta", len(src) - len(orig))
