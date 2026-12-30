#!/usr/bin/env python3
"""v35-C 套用修正到副本 vb1_decoder.py / vb1_gui.py（主程式未改）。
每項 replace 斷言次數，避免靜默漏套。"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))

def edit(fname, pairs):
    p = os.path.join(HERE, fname)
    src = open(p, encoding="utf-8").read()
    for old, new, cnt in pairs:
        n = src.count(old)
        assert n == cnt, f"{fname}: count {n} != {cnt} for {old[:80]!r}"
        src = src.replace(old, new)
    open(p, "w", encoding="utf-8").write(src)
    print(fname, "edits", len(pairs))

DEC = []
# --- 1. 設計屬性 designer 對齊填充 ---
DEC.append((
'''def _exp_render_form(version, form, module, stats, target_vb6,''',
'''def _exp_pad_design_lines(prop_lines):
    """設計屬性行 designer 對齊（第三十五輪 C）：真 designer
    文字 FRM 62 檔（VERSION 2.00×49、4.00×13，去重）設計段
    7,822 行全為 prop 名補齊 16 欄 + "=   " + 值（v34 僅
    13 檔對照、偏差明列未修）。僅改空白不改值；prop 名
    >16 欄者真檔無例，以單空白分隔（推定明標）。Font 區塊
    內行（前導 3 空白）同規則；BeginProperty/註解不動。
    IDE 是否在意對齊無實測，格式對齊 designer 為目的。"""
    out = []
    for ln in prop_lines:
        m = re.match(r"^(\\s*)([A-Za-z_]\\w*)\\s*=\\s*(.*)$", ln)
        if not m or ln.lstrip().startswith("'"):
            out.append(ln)
            continue
        indent, prop, rest = m.groups()
        field = prop.ljust(16) if len(prop) <= 16 else prop + " "
        out.append(f"{indent}{field}=   {rest}")
    return out


def _exp_render_form(version, form, module, stats, target_vb6,''', 1))
DEC.append((
'''    lines.extend("   " + ln
                 for ln in _exp_sort_design_lines(_form_props))''',
'''    lines.extend("   " + ln for ln in _exp_pad_design_lines(
        _exp_sort_design_lines(_form_props)))''', 1))
DEC.append((
'''        lines.extend(ind + "   " + ln
                     for ln in _exp_sort_design_lines(_ctl_props))''',
'''        lines.extend(ind + "   " + ln
                     for ln in _exp_pad_design_lines(
                         _exp_sort_design_lines(_ctl_props)))''', 1))
# --- 2. 生成 LinkTopic 用 designer 預設 "Form1" ---
DEC.append((
'''        _form_props.append(f'LinkTopic = "{form_name}"'
                           "   ' [generated]")''',
'''        # 第三十五輪 C：designer 生成 LinkTopic 預設 "Form1"
        # （真 VB4 FRM 13/13 表單名各異仍為 Form1；VB6 公開
        # 範例同），非表單名
        _form_props.append('LinkTopic = "Form1"'
                           "   ' [generated]")''', 1))
DEC.append((
'''        lines.append(f'   LinkTopic = "{form_name}"'
                     "   ' [generated]")''',
'''        lines.append('   LinkTopic            =   "Form1"'
                     "   ' [generated]")''', 1))
# --- 3. 往返檢查擴項：對齊 + 列舉值域 + 布林擴列 ---
DEC.append((
'''        for _bm2 in re.finditer(
                r"(?m)^\\s*(Enabled|Visible|Checked|Underline|"
                r"Italic|Strikethrough|AutoSize|WordWrap|MultiLine|"
                r"Locked|TabStop|Cancel|Default|ClipControls|"
                r"ControlBox|MaxButton|MinButton)"
                r"\\s*=\\s*(-?\\d+)\\s*(?:'.*)?$", ftext):''',
'''        for _bm2 in re.finditer(
                r"(?m)^\\s*(Enabled|Visible|Checked|Underline|"
                r"Italic|Strikethrough|AutoSize|WordWrap|MultiLine|"
                r"Locked|TabStop|Cancel|Default|ClipControls|"
                r"ControlBox|MaxButton|MinButton|KeyPreview|"
                r"AutoRedraw|FontTransparent|MDIChild|Stretch|"
                r"Sorted|WindowList|NegotiatePosition)"
                r"\\s*=\\s*(-?\\d+)\\s*(?:'.*)?$", ftext):''', 1))
DEC.append((
'''        chk("code_string_literals_closed",
            _exp_string_literals_closed(ftext))
        target_vb6 = (parsed["version"] == "5.00")''',
'''        chk("code_string_literals_closed",
            _exp_string_literals_closed(ftext))
        # 第三十五輪 C 往返擴項：設計屬性對齊（真 designer
        # 62 檔 7,822 行 prop 補齊 16 欄 + "=   "；每 FRM
        # 計 1 項避免逐行灌分母）、內建類別列舉值域（公開
        # VB 屬性值域；VBX 自訂類別值域未知不查，如 SSPanel
        # Alignment 0-8、Shape BorderStyle 0-6 為類別專屬）
        _design_lines = []
        _dstack = []
        _enum_ranges = {
            ("Form", "BorderStyle"): (0, 5),
            ("VB.Form", "BorderStyle"): (0, 5),
            ("MDIForm", "BorderStyle"): (0, 5),
            ("VB.MDIForm", "BorderStyle"): (0, 5),
            ("Shape", "BorderStyle"): (0, 6),
            ("VB.Shape", "BorderStyle"): (0, 6),
            ("Line", "BorderStyle"): (0, 6),
            ("VB.Line", "BorderStyle"): (0, 6),
        }
        _enum_generic = {
            "ScaleMode": (0, 7), "WindowState": (0, 2),
            "StartUpPosition": (0, 3), "DrawMode": (1, 16),
            "DrawStyle": (0, 6), "FillStyle": (0, 7),
            "Shape": (0, 5), "ScrollBars": (0, 3),
            "DragMode": (0, 1), "BackStyle": (0, 1),
            "Appearance": (0, 1), "MultiSelect": (0, 2),
            "MousePointer": (0, 15),
        }
        _builtin_cls = {
            "Form", "MDIForm", "PictureBox", "Label", "Frame",
            "CheckBox", "OptionButton", "ComboBox", "ListBox",
            "TextBox", "CommandButton", "Timer", "DriveListBox",
            "DirListBox", "FileListBox", "Shape", "Line",
            "Image", "Data", "OLE", "Menu", "HScrollBar",
            "VScrollBar"}
        for _ln in ftext.split("\\n"):
            _s = _ln.strip()
            _bm3 = re.match(r"Begin\\s+(\\S+)\\s+(\\S+)\\s*$", _s)
            if _bm3:
                _dstack.append(_bm3.group(1))
                continue
            if _s.startswith("BeginProperty"):
                _dstack.append("BeginProperty")
                continue
            if _s in ("End", "EndProperty"):
                if _dstack:
                    _dstack.pop()
                if not _dstack:
                    break
                continue
            _pm3 = re.match(
                r"^(\\s*)([A-Za-z_]\\w*)(\\s*)=(\\s*)(.*)$",
                _ln.rstrip("\\r"))
            if _pm3 and _dstack:
                _design_lines.append(_pm3.groups())
                _cls3 = _dstack[-1]
                _prop3 = _pm3.group(2)
                _v3 = _pm3.group(5).split("'")[0].strip()
                _rng = _enum_ranges.get((_cls3, _prop3))
                if _rng is None and _prop3 in _enum_generic and (
                        _cls3.startswith("VB.")
                        or _cls3 in _builtin_cls):
                    _rng = _enum_generic[_prop3]
                if _rng is not None and re.fullmatch(r"-?\\d+", _v3):
                    chk("frm_enum_value_range",
                        _rng[0] <= int(_v3) <= _rng[1])
        if _design_lines:
            chk("frm_design_prop_alignment", all(
                len(_p) + len(_pad) == 16 and _sp == "   "
                for _ind, _p, _pad, _sp, _rest in _design_lines
                if len(_p) <= 16))
        target_vb6 = (parsed["version"] == "5.00")''', 1))
# --- 4. WinLite blocker 同步 v35 否證 ---
DEC.append((
'''"v33「非加密」推定對 seg2 撤回；seg3 條件熵"
                "顯著低於洗牌（4.052 vs 4.662）且尾段週期"
                "重複，序列結構證實",''',
'''"v33「非加密」推定對 seg2 撤回；seg3 條件熵"
                "顯著低於洗牌（4.052 vs 4.662）且尾段週期"
                "重複，序列結構證實；v35-C escape-byte（6,144 組"
                "×2 segment）、nibble token、LZRW1 形、Elias "
                "gamma bitstream、byte 變換後 flag-LZSS 網格"
                "皆 exact=0，維持僅偵測",''', 1))
# --- 5. 轉介：runtime 名正規化 + VB5! header + bound import ---
DEC.append((
'''    norm = {}
    for name in import_names or []:
        base = re.split(r"[\\\\/]", str(name))[-1].upper()''',
'''    norm = {}
    for name in import_names or []:
        base = re.split(r"[\\\\/]", str(name))[-1].strip().upper()''', 1))
DEC.append((
'''    delay_imports = []
    if dd_base + 13 * 8 + 8 <= len(data):''',
'''    delay_imports = []
    bound_imports = []
    if dd_base + 11 * 8 + 8 <= len(data):
        # 第三十五輪 C：bound import 目錄（index 11），
        # IMAGE_BOUND_IMPORT_DESCRIPTOR 8B，OffsetModuleName
        # 為距目錄起點的偏移；runtime 名僅在 bound 表時亦辨識
        _b_rva, _b_size = struct.unpack_from(
            "<II", data, dd_base + 11 * 8)
        _bp = rva_to_off(_b_rva) if _b_rva else None
        _bguard = 0
        while _bp is not None and _bp + 8 <= len(data) \\
                and _bguard < 256:
            _bguard += 1
            _ts, _name_off, _nrefs = struct.unpack_from(
                "<IHH", data, _bp)
            if not _ts and not _name_off and not _nrefs:
                break
            _no = rva_to_off(_b_rva + _name_off) if _name_off else None
            if _no is not None:
                _end = data.find(b"\\x00", _no)
                if _end > _no:
                    bound_imports.append(data[_no:_end].decode(
                        "latin1", "replace"))
            _bp += 8 + _nrefs * 8
    if dd_base + 13 * 8 + 8 <= len(data):''', 1))
DEC.append((
'''    return {"machine": machine, "is_dll": bool(characteristics & 0x2000),
            "is64": is64, "sections": [s["name"] for s in sections],
            "imports": imports, "delay_imports": delay_imports}''',
'''    # 第三十五輪 C：VB5/VB6 EXEPROJECTINFO（VBHeader）靜態
    # 辨識。公開結構：szVbMagic "VB5!"（VB5/VB6 共同）、
    # wRuntimeBuild、szLangDll[14]、szSecLangDll[14]；入口
    # push header 位址後 call ThunRTMain。import 被剝除/
    # 封裝時 header 仍可辨識（版本未區分，不假定 VB5/VB6）。
    # 驗證：lang 欄為 "*" 開頭或 *.DLL 字串、header 後
    # 指標欄落在映像範圍，避免資源字串誤判。
    vb_header = None
    _img_base2 = 0
    _ib2 = opt + (24 if is64 else 28)
    if _ib2 + (8 if is64 else 4) <= len(data):
        _img_base2 = struct.unpack_from(
            "<Q" if is64 else "<I", data, _ib2)[0]
    _entry_rva = struct.unpack_from("<I", data, opt + 16)[0] \\
        if opt + 20 <= len(data) else 0
    _entry_off = rva_to_off(_entry_rva) if _entry_rva else None
    _cands = []
    if _entry_off is not None and data[_entry_off:_entry_off + 1] \\
            == b"\\x68" and _entry_off + 5 <= len(data):
        _va = struct.unpack_from("<I", data, _entry_off + 1)[0]
        _ho = rva_to_off(_va - _img_base2) if _img_base2 else None
        if _ho is not None:
            _cands.append((_ho, "entry-push"))
    _pos = 0
    while True:
        _pos = data.find(b"VB5!", _pos)
        if _pos < 0 or len(_cands) > 8:
            break
        if all(_pos != _c[0] for _c in _cands):
            _cands.append((_pos, "signature-scan"))
        _pos += 4
    for _ho, _via in _cands:
        if data[_ho:_ho + 4] != b"VB5!" or _ho + 52 > len(data):
            continue
        _lang = data[_ho + 6:_ho + 20].split(b"\\x00")[0]
        if not (_lang.startswith(b"*")
                or _lang.upper().endswith(b".DLL")):
            continue
        _ptrs = struct.unpack_from("<III", data, _ho + 40)
        _img_end = _img_base2 + max(
            [_s["vaddr"] + max(_s["vsize"], _s["raw_size"])
             for _s in sections] + [len(data)])
        if not any(_img_base2 <= _p < _img_end
                   for _p in _ptrs if _p):
            continue
        vb_header = {
            "offset": _ho, "via": _via,
            "runtime_build": struct.unpack_from(
                "<H", data, _ho + 4)[0],
            "lang_dll": _lang.decode("latin1", "replace")}
        break
    return {"machine": machine, "is_dll": bool(characteristics & 0x2000),
            "is64": is64, "sections": [s["name"] for s in sections],
            "imports": imports, "delay_imports": delay_imports,
            "bound_imports": bound_imports, "vb_header": vb_header}''', 1))
edit("vb1_decoder.py", DEC)
print("decoder part1 ok")

DEC2 = []
# --- 6. scan 結構欄位 referral_kind/label + 傳播 ---
DEC2.append((
'''           "unpacked_scan": None, "referral": None,
           "referral_url": None,''',
'''           "unpacked_scan": None, "referral": None,
           "referral_url": None, "referral_kind": None,
           "referral_label": None, "vb_header": None,''', 1))
DEC2.append((
'''            if _sub["vb_version"] is not None:
                out["vb_version"] = _sub["vb_version"]
                out["code_kind"] = _sub["code_kind"]
                out["referral"] = _sub.get("referral")
                out["referral_url"] = _sub.get("referral_url")
        except Exception as _exc:
            out["evidence"].append(f"MS 解壓失敗：{_exc}")''',
'''            if _sub["vb_version"] is not None or _sub.get("referral"):
                out["vb_version"] = _sub["vb_version"]
                out["code_kind"] = _sub["code_kind"]
                out["referral"] = _sub.get("referral")
                out["referral_url"] = _sub.get("referral_url")
                out["referral_kind"] = _sub.get("referral_kind")
                out["referral_label"] = _sub.get("referral_label")
        except Exception as _exc:
            out["evidence"].append(f"MS 解壓失敗：{_exc}")''', 1))
# --- 7. 文字 designer 檔：VERSION 4.00 / .cls / .vbg ---
DEC2.append((
'''    head = data[:64].decode("latin1", "replace")
    if head.lstrip().startswith("VERSION") and "Begin " in \\
            data[:4096].decode("latin1", "replace"):''',
'''    head = data[:64].decode("latin1", "replace")
    if head.lstrip().startswith("VBGROUP"):
        # 第三十五輪 C：VB5/VB6 專案群組（公開格式 VBGROUP 5.0）
        out.update(format="vbg-group", code_kind="project-file",
                   referral_kind="vb56", referral_label="VB5/VB6")
        out["evidence"].append("VBGROUP 專案群組（VB5/VB6 格式）")
        out["referral"] = (
            "此檔案為 VB5/VB6 專案群組（.vbg，版本未區分），"
            "本解碼器僅支援 VB1/VB2/VB3；可用張書維的 "
            "VB6 反編譯器處理：" + VB6_DECOMPILER_REPO)
        out["referral_url"] = VB6_DECOMPILER_REPO
        return out
    if re.match(r"\\s*VERSION\\s+1\\.0\\s+CLASS", head):
        # 第三十五輪 C：VB4/VB5/VB6 類別模組（VERSION 1.0
        # CLASS + BEGIN/END；版本無法由檔頭區分，不假定）
        out.update(format="text-cls", code_kind="class-module",
                   referral_kind="vb456",
                   referral_label="VB4/VB5/VB6")
        out["evidence"].append(
            "VERSION 1.0 CLASS 類別模組（VB4 起，版本未區分）")
        out["referral"] = (
            "此檔案為 VB4/VB5/VB6 類別模組（.cls，版本未區分），"
            "本解碼器僅支援 VB1/VB2/VB3；若為 VB5/VB6 可用"
            "張書維的 VB6 反編譯器處理：" + VB6_DECOMPILER_REPO)
        out["referral_url"] = VB6_DECOMPILER_REPO
        return out
    if head.lstrip().startswith("VERSION") and "Begin " in \\
            data[:4096].decode("latin1", "replace"):''', 1))
DEC2.append((
'''            out["referral_url"] = VB6_DECOMPILER_REPO
        elif _vm:
            out["vb_version"] = 3 if _vm.group(1) == "2" else None
        return out''',
'''            out["referral_url"] = VB6_DECOMPILER_REPO
            out["referral_kind"] = "vb56"
            out["referral_label"] = "VB5/VB6"
        elif _vm and _vm.group(1) == "4":
            # 第三十五輪 C：VERSION 4.00 為 VB4 designer 表單
            # （真檔 13 檔：VB. 前綴類別、Attribute 三欄、
            # BeginProperty Font 小寫欄）；VB4 未支援且 VB6
            # 反編譯器支援與否未驗證，不假轉介
            out["vb_version"] = 4
            out["referral_kind"] = "vb4"
            out["referral_label"] = "VB4"
            out["evidence"].append(
                "VERSION 4.00（VB4 designer 格式）")
        elif _vm:
            out["vb_version"] = 3 if _vm.group(1) == "2" else None
        return out''', 1))
# --- 8. VBP Type 有無分 VB5/6 vs VB4；MAK 辨識 ---
DEC2.append((
'''    if ext == ".vbp" or head.lstrip().startswith("Type="):
        _txt = data[:8192].decode("latin1", "replace")
        if "Form=" in _txt or "Module=" in _txt:
            # 第三十四輪 C：VB5/VB6 專案檔（.vbp）辨識轉介
            out.update(format="vbp-project",
                       code_kind="project-file")
            out["evidence"].append(
                "VBP 專案清單（Type/Form/Module，VB5/VB6 格式，"
                "版本未區分）")
            out["referral"] = (
                "此檔案為 VB5/VB6 專案檔（.vbp，版本未區分），"
                "本解碼器僅支援 VB1/VB2/VB3；可用張書維的 "
                "VB6 反編譯器處理：" + VB6_DECOMPILER_REPO)
            out["referral_url"] = VB6_DECOMPILER_REPO
            return out''',
'''    if ext == ".vbp" or head.lstrip().startswith("Type="):
        _txt = data[:8192].decode("latin1", "replace")
        if "Form=" in _txt or "Module=" in _txt or "Class=" in _txt:
            if head.lstrip().startswith("Type="):
                # 第三十四輪 C：VB5/VB6 專案檔（.vbp）辨識轉介
                out.update(format="vbp-project",
                           code_kind="project-file",
                           referral_kind="vb56",
                           referral_label="VB5/VB6")
                out["evidence"].append(
                    "VBP 專案清單（Type/Form/Module，VB5/VB6 格式，"
                    "版本未區分）")
                out["referral"] = (
                    "此檔案為 VB5/VB6 專案檔（.vbp，版本未區分），"
                    "本解碼器僅支援 VB1/VB2/VB3；可用張書維的 "
                    "VB6 反編譯器處理：" + VB6_DECOMPILER_REPO)
                out["referral_url"] = VB6_DECOMPILER_REPO
            else:
                # 第三十五輪 C：無 Type= 首行之 .vbp 為 VB4
                # 專案檔形式（真檔 3DDemo.vbp：Form/Module
                # 交錯、ProjWinSize 尾段；VB5/6 首行 Type=）。
                # VB4 未支援，不假轉介
                out.update(format="vbp-project", vb_version=4,
                           code_kind="project-file",
                           referral_kind="vb4",
                           referral_label="VB4")
                out["evidence"].append(
                    "VBP 專案清單無 Type= 首行（VB4 形式，"
                    "真檔對照）")
            return out
    if ext == ".mak" and b"ProjWinSize=" in data[:8192]:
        # 第三十五輪 C：VB2/VB3 MAK 專案檔辨識（真檔 38 檔
        # 尾段 ProjWinSize/ProjWinShow/...；版本未區分）
        out.update(format="mak-project", code_kind="project-file",
                   referral_label="VB2/VB3")
        out["evidence"].append(
            "MAK 專案清單（ProjWinSize 尾段，VB2/VB3 格式，"
            "版本未區分）")
        return out''', 1))
# --- 9. PE：bound import + VB5! header + .NET ---
DEC2.append((
'''        _ver, _dll = _vb_runtime_version(
            pe["imports"] + pe.get("delay_imports", []))
        if _ver:''',
'''        _all_imports = (pe["imports"] + pe.get("delay_imports", [])
                        + pe.get("bound_imports", []))
        _ver, _dll = _vb_runtime_version(_all_imports)
        out["vb_header"] = pe.get("vb_header")
        if _ver:''', 1))
DEC2.append((
'''            _via = ("delay-load import" if _dll in
                    pe.get("delay_imports", []) and
                    _dll not in pe["imports"] else "import")
            out["evidence"].append(f"{_via} {_dll}")
            out["referral"] = vb56_referral_text(_ver)
            out["referral_url"] = vb56_referral_url(_ver)
            if _ver == 4:''',
'''            _via = ("delay-load import" if _dll in
                    pe.get("delay_imports", []) and
                    _dll not in pe["imports"] else
                    "bound import" if _dll in
                    pe.get("bound_imports", []) and
                    _dll not in pe["imports"] else "import")
            out["evidence"].append(f"{_via} {_dll}")
            out["referral"] = vb56_referral_text(_ver)
            out["referral_url"] = vb56_referral_url(_ver)
            out["referral_kind"] = "vb56" if _ver >= 5 else "vb4"
            out["referral_label"] = f"VB{_ver}"
            if _ver == 4:''', 1))
DEC2.append((
'''        if ext == ".ocx":
            out["is_ocx"] = True
            out["evidence"].append("副檔名 .ocx（PE DLL）")''',
'''        if not _ver and pe.get("vb_header"):
            # 第三十五輪 C：無 runtime import 但有 VB5! header
            # （import 剝除/封裝）；VB5/VB6 共同魔數，版本
            # 未區分、vb_version 不假定，仍轉介
            _vh = pe["vb_header"]
            out["code_kind"] = "VB5/VB6（VB5! header，版本未區分）"
            out["referral_kind"] = "vb56"
            out["referral_label"] = "VB5/VB6"
            out["evidence"].append(
                f"VB5! EXEPROJECTINFO @{_vh['offset']:#x}"
                f"（{_vh['via']}，runtime build "
                f"{_vh['runtime_build']}，lang {_vh['lang_dll']}）")
            out["referral"] = (
                "此檔案為 VB5/VB6 程式（VB5! header，版本"
                "未區分），本解碼器僅支援 VB1/VB2/VB3；可用"
                "張書維的 VB6 反編譯器處理："
                + VB6_DECOMPILER_REPO)
            out["referral_url"] = VB6_DECOMPILER_REPO
        if not _ver and any(
                re.split(r"[\\\\/]", str(_n))[-1].strip().upper()
                in ("MSCOREE.DLL", "MSCOREE")
                for _n in _all_imports):
            # 第三十五輪 C：.NET（CLR）辨識，與 VB6 明確區分，
            # 不轉介 VB6 反編譯器（不適用）
            out["code_kind"] = ".NET（CLR）"
            out["referral_kind"] = "dotnet"
            out["referral_label"] = ".NET"
            out["evidence"].append("import mscoree.dll（.NET CLR）")
            out["referral"] = (
                "此檔案為 .NET 程式（mscoree/CLR），非 VB6；"
                "本解碼器僅支援 VB1/VB2/VB3，VB6 反編譯器"
                "不適用。")
            out["referral_url"] = None
        if ext == ".ocx":
            out["is_ocx"] = True
            out["evidence"].append("副檔名 .ocx（PE DLL）")''', 1))
DEC2.append((
'''                if _sub["vb_version"] is not None:
                    out["vb_version"] = _sub["vb_version"]
                    out["code_kind"] = _sub["code_kind"]
                    out["referral"] = _sub.get("referral")
                    out["referral_url"] = _sub.get("referral_url")
                    out["imports"] = _sub["imports"]''',
'''                if _sub["vb_version"] is not None or _sub.get("referral"):
                    out["vb_version"] = _sub["vb_version"]
                    out["code_kind"] = _sub["code_kind"]
                    out["referral"] = _sub.get("referral")
                    out["referral_url"] = _sub.get("referral_url")
                    out["referral_kind"] = _sub.get("referral_kind")
                    out["referral_label"] = _sub.get("referral_label")
                    out["imports"] = _sub["imports"]''', 1))
# --- 10. analyze_pe_dll 轉介欄位 ---
DEC2.append((
'''    _scan = _scan_pe(data) or {}
    vb_version, _rt_dll = _vb_runtime_version(
        pe["imports"] + _scan.get("delay_imports", []))''',
'''    _scan = _scan_pe(data) or {}
    vb_version, _rt_dll = _vb_runtime_version(
        pe["imports"] + _scan.get("delay_imports", [])
        + _scan.get("bound_imports", []))
    _referral = vb56_referral_text(vb_version)
    _referral_url = vb56_referral_url(vb_version)
    _referral_kind = ("vb56" if vb_version and vb_version >= 5
                      else "vb4" if vb_version == 4 else None)
    if not vb_version and _scan.get("vb_header"):
        _referral_kind = "vb56"
        _referral = (
            "此檔案為 VB5/VB6 程式（VB5! header，版本未區分），"
            "本解碼器僅支援 VB1/VB2/VB3；可用張書維的 VB6 "
            "反編譯器處理：" + VB6_DECOMPILER_REPO)
        _referral_url = VB6_DECOMPILER_REPO
    if not vb_version and any(
            re.split(r"[\\\\/]", str(_n))[-1].strip().upper()
            in ("MSCOREE.DLL", "MSCOREE")
            for _n in pe["imports"]):
        _referral_kind = "dotnet"
        _referral = ("此檔案為 .NET 程式（mscoree/CLR），非 VB6；"
                     "VB6 反編譯器不適用。")
        _referral_url = None''', 1))
DEC2.append((
'''            "referral": vb56_referral_text(vb_version),
            "referral_url": vb56_referral_url(vb_version),''',
'''            "referral": _referral,
            "referral_url": _referral_url,
            "referral_kind": _referral_kind,
            "vb_header": _scan.get("vb_header"),''', 1))
DEC2.append((
'''                + ("；" + vb56_referral_text(vb_version)
                   if vb56_referral_text(vb_version) else ""),''',
'''                + ("；" + _referral if _referral else ""),''', 1))
edit("vb1_decoder.py", DEC2)
print("decoder part2 ok")

GUI = []
GUI.append((
'''def vb56_scan_for_path(exe_path):
    """VB5/VB6 辨識（第三十四輪 C）：回 (版本, 轉介文字, 網址)；
    非 VB5/VB6 或讀檔失敗回 (None, None, None)。與核心 --scan
    同一判定（含 UPX/MS 解包後、delay-load import）。"""
    try:
        if not exe_path or not os.path.isfile(exe_path):
            return None, None, None
        scan = core.scan_format(exe_path)
    except Exception:
        return None, None, None
    if scan.get("referral"):
        return scan.get("vb_version"), scan["referral"], \\
            scan.get("referral_url")
    return None, None, None''',
'''def vb_scan_for_path(exe_path):
    """格式掃描（第三十五輪 C）：回核心 scan dict 或 None。
    referral_kind 分 vb56/vb4/vb456/dotnet，GUI 依 kind
    顯示，不把 .NET/VB4 誤標 VB5/VB6。"""
    try:
        if not exe_path or not os.path.isfile(exe_path):
            return None
        return core.scan_format(exe_path)
    except Exception:
        return None


def vb56_scan_for_path(exe_path):
    """VB5/VB6 辨識（第三十四輪 C）：回 (版本, 轉介文字, 網址)；
    非 VB5/VB6 或讀檔失敗回 (None, None, None)。與核心 --scan
    同一判定（含 UPX/MS 解包後、delay-load import）。
    第三十五輪 C：僅 referral_kind=vb56 時回轉介。"""
    scan = vb_scan_for_path(exe_path)
    if scan and scan.get("referral_kind") == "vb56" \\
            and scan.get("referral"):
        return scan.get("vb_version"), scan["referral"], \\
            scan.get("referral_url")
    return None, None, None''', 1))
GUI.append((
'''    try:
        if not exe_path or not os.path.isfile(exe_path):
            return False
        return core.scan_format(exe_path).get("vb_version") == 4
    except Exception:
        return False''',
'''    scan = vb_scan_for_path(exe_path)
    return bool(scan) and (scan.get("vb_version") == 4
                           or scan.get("referral_kind") == "vb4")''', 1))
GUI.append((
'''    ver56, referral, _url = vb56_scan_for_path(exe_path)
    if referral:
        _vt = f"VB{ver56}" if ver56 else "VB5/VB6"
        return f"「{name}」是 {_vt} 程式。\\n\\n" + referral
    if vb4_for_path(exe_path):''',
'''    ver56, referral, _url = vb56_scan_for_path(exe_path)
    if referral:
        _vt = f"VB{ver56}" if ver56 else "VB5/VB6"
        return f"「{name}」是 {_vt} 程式。\\n\\n" + referral
    _scan = vb_scan_for_path(exe_path)
    if _scan and _scan.get("referral_kind") == "dotnet":
        return f"「{name}」是 .NET 程式。\\n\\n" + _scan["referral"]
    if _scan and _scan.get("referral_kind") == "vb456":
        return (f"「{name}」是 VB4/VB5/VB6 類別模組。\\n\\n"
                + _scan["referral"])
    if vb4_for_path(exe_path):''', 1))
GUI.append((
'''        self.referral_url = None
        self.referral_btn = ttk.Button(
            bar, text="複製 VB6 反編譯器網址",
            command=self._copy_referral_url, state="disabled")
        self.referral_btn.pack(side="right", padx=(8, 0))''',
'''        self.referral_url = None
        self.referral_btn = ttk.Button(
            bar, text="複製 VB6 反編譯器網址",
            command=self._copy_referral_url, state="disabled")
        self.referral_btn.pack(side="right", padx=(8, 0))
        # 第三十五輪 C：直接開啟轉介網址（複製鈕保留）
        self.referral_open_btn = ttk.Button(
            bar, text="開啟 VB6 反編譯器網頁",
            command=self._open_referral_url, state="disabled")
        self.referral_open_btn.pack(side="right", padx=(8, 0))''', 1))
GUI.append((
'''    def _copy_referral_url(self):
        if not self.referral_url:
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(self.referral_url)
        self.set_status(f"已複製轉介網址：{self.referral_url}")''',
'''    def _copy_referral_url(self):
        if not self.referral_url:
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(self.referral_url)
        self.set_status(f"已複製轉介網址：{self.referral_url}")

    def _open_referral_url(self):
        if not self.referral_url:
            return
        import webbrowser
        webbrowser.open(self.referral_url)
        self.set_status(f"已開啟轉介網頁：{self.referral_url}")''', 1))
GUI.append((
'''        self.referral_url = referral_url
        if hasattr(self, "referral_btn"):
            self.referral_btn.configure(
                state="normal" if referral_url else "disabled")''',
'''        self.referral_url = referral_url
        if hasattr(self, "referral_btn"):
            self.referral_btn.configure(
                state="normal" if referral_url else "disabled")
        if hasattr(self, "referral_open_btn"):
            self.referral_open_btn.configure(
                state="normal" if referral_url else "disabled")''', 1))
edit("vb1_gui.py", GUI)
print("gui ok")
