#!/usr/bin/env python3
"""v34-C 套用腳本：修改 work_v34/c_ide_ne 副本（decoder/gui），
主程式不動。每項取代皆 assert 命中次數。"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def patch(fname, pairs):
    p = os.path.join(HERE, fname)
    s = open(p, encoding="utf-8").read()
    for old, new, n in pairs:
        assert s.count(old) == n, (fname, old[:70], s.count(old), n)
        s = s.replace(old, new)
    open(p, "w", encoding="utf-8").write(s)
    print(fname, "patched", len(pairs))


DEC = [
    # 1. CommonDialog -> CMDIALOG.VBX 對映（真 MAK FCCTST.MAK
    #    CMDIALOG.VBX、語料 MAK 20 例；此前缺對映使推定補行與
    #    前綴去假影的已知宇宙都漏此檔）
    ("    'VBX:ccMouseWatch': ('CCMOUSE.VBX',),",
     "    'VBX:CommonDialog': ('CMDIALOG.VBX',),\n"
     "    'VBX:ccMouseWatch': ('CCMOUSE.VBX',),", 1),

    # 2. 設計屬性字母序（真 designer FRM 13 檔 220 區塊全字母序、
    #    fileformats.org VB6 亦然；舊匯出沿串流序僅約 4% 字母序。
    #    值不變、僅排序；BeginProperty Font 區塊以 Font 為鍵整塊移動）
    ('''def _exp_render_form(version, form, module, stats, target_vb6,''',
     '''def _exp_sort_design_lines(prop_lines):
    """設計屬性行字母序（第三十四輪 C）：真 designer 文字 FRM
    （語料 13 檔 VERSION 2.00、220 區塊）屬性全字母序，
    fileformats.org VB6 forms 亦載 designer 字母序；舊匯出沿
    二進位串流序。僅排序不改值；BeginProperty...EndProperty
    整塊以屬性名（Font）為鍵；註解行不入本函式（呼叫端已分流
    至 design notes）。IDE 是否在意順序無實測證據，格式對齊
    designer 為目的，明標推定。"""
    units = []
    i = 0
    while i < len(prop_lines):
        ln = prop_lines[i]
        s = ln.strip()
        if s.startswith("BeginProperty"):
            block = [ln]
            i += 1
            while i < len(prop_lines):
                block.append(prop_lines[i])
                if prop_lines[i].strip() == "EndProperty":
                    i += 1
                    break
                i += 1
            parts = s.split()
            key = parts[1] if len(parts) > 1 else "BeginProperty"
            units.append((key.lower(), block))
            continue
        m = re.match(r"([A-Za-z_]\\w*)\\s*=", s)
        units.append(((m.group(1).lower() if m else s.lower()),
                      [ln]))
        i += 1
    units.sort(key=lambda u: u[0])  # stable: 同名保原序
    return [ln for _k, block in units for ln in block]


def _exp_render_form(version, form, module, stats, target_vb6,''', 1),

    # 2b. 表單層屬性排序
    ('''    for ln in _exp_prop_lines(version, "Form", form_ctl, frx, stats,
                              target_vb6):
        if ln.lstrip().startswith("'"):
            design_notes.append((form_name, ln.strip()[1:].strip()))
        else:
            lines.append("   " + ln)''',
     '''    _form_props = []
    for ln in _exp_prop_lines(version, "Form", form_ctl, frx, stats,
                              target_vb6):
        if ln.lstrip().startswith("'"):
            design_notes.append((form_name, ln.strip()[1:].strip()))
        else:
            _form_props.append(ln)
    if target_vb6 and not any(
            ln.strip().startswith("LinkTopic")
            for ln in _form_props):
        _form_props.append(f'LinkTopic = "{form_name}"'
                           "   ' [generated]")
        stats.inferred_lines += 1
    lines.extend("   " + ln
                 for ln in _exp_sort_design_lines(_form_props))''', 1),

    # 2c. 控制項層屬性排序
    ('''        lines.append(f"{ind}Begin {begin_cls} {name}")
        for ln in _exp_prop_lines(version, cls_raw or cls, ctl, frx,
                                  stats, target_vb6):
            if ln.lstrip().startswith("'"):
                design_notes.append((name, ln.strip()[1:].strip()))
            else:
                lines.append(ind + "   " + ln)''',
     '''        lines.append(f"{ind}Begin {begin_cls} {name}")
        _ctl_props = []
        for ln in _exp_prop_lines(version, cls_raw or cls, ctl, frx,
                                  stats, target_vb6):
            if ln.lstrip().startswith("'"):
                design_notes.append((name, ln.strip()[1:].strip()))
            else:
                _ctl_props.append(ln)
        lines.extend(ind + "   " + ln
                     for ln in _exp_sort_design_lines(_ctl_props))''', 1),

    # 3. VBX 前綴假影 cohort 擴充：數字前綴（PLANNER 7CMDIALOG/
    #    7MHGCMB/7MHGTXT/7SBCHOOK、HotButton 7MHVIEW；同清單
    #    THREED/MCI 已證去前綴）。stem>8 在 8.3 不可能存在，
    #    前綴不限字母；數字前綴 cohort（>=2 項同數字、至少一項
    #    已證假影、且本名非已知真檔如 3DLABEL）整組去前綴，
    #    推定明標（stats 計數、復原報告既有揭露）。
    ('''    _prefix_n = _Counter(x[0] for x in _orig_vbx if x)
    vbx_files = []''',
     '''    _prefix_n = _Counter(x[0] for x in _orig_vbx if x)
    # 第三十四輪 C：數字前綴 cohort。PLANNER 清單
    # 7CMDIALOG/7MHGCMB/7MHGTXT/7SBCHOOK + 已去前綴的
    # THREED（原 7THREED）、HotButton 7MHVIEW + MCI（原 7MCI）：
    # 同一結構 byte '7' 併入每項 VBX 名。已證假影成員存在時，
    # 同數字前綴且非已知真檔名（3DLABEL 等）者整組去前綴。
    _digit_cohort = set()
    for _pfx in {x[0] for x in _orig_vbx if x and x[0].isdigit()}:
        _members = [x for x in _orig_vbx if x.startswith(_pfx)]
        _proven = any(x[1:] in _known_vbx or len(x) - 4 > 8
                      for x in _members)
        if len(_members) >= 2 and _proven:
            _digit_cohort.add(_pfx)
    vbx_files = []''', 1),
    ('''            if (len(_stem) > 1 and _stripped in _known_vbx
                    and _prefix_n[base_f[0]] >= 2) or (
                    len(_stem) > 8 and base_f[0].isalpha()
                    and len(_stripped) - 4 <= 8
                    and re.fullmatch(
                        r"[A-Z0-9_][A-Z0-9_ -]*\\.VBX", _stripped)):''',
     '''            if (len(_stem) > 1 and _stripped in _known_vbx
                    and _prefix_n[base_f[0]] >= 2) or (
                    len(_stem) > 8 and base_f[0].isalnum()
                    and len(_stripped) - 4 <= 8
                    and re.fullmatch(
                        r"[A-Z0-9_][A-Z0-9_ -]*\\.VBX", _stripped)) or (
                    base_f[0] in _digit_cohort
                    and base_f not in _known_vbx
                    and len(_stem) > 2
                    and re.fullmatch(
                        r"[A-Z][A-Z0-9_]*\\.VBX", _stripped)):''', 1),

    # 4. parse_exported_project splitlines 根因：latin1 byte 0x85
    #    (NEL) 等被 Python splitlines 當行界，字串字面值內的
    #    0x85 使行被截斷（ENCRYP frm_string_value_format 假失敗）。
    #    匯出行界僅 CRLF，改 split("\\n")。
    ('''    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]''',
     '''    lines = [ln.strip() for ln in text.split("\\n") if ln.strip()]''', 1),
    ('''                _first = open(_bp, "rb").read().decode(
                    "latin1").splitlines()''',
     '''                _first = open(_bp, "rb").read().decode(
                    "latin1").split("\\n")''', 1),
    ("        for _ln in ftext.splitlines():",
     "        for _ln in ftext.split(\"\\n\"):", 2),

    # 5. 往返新檢查種類（v34-C，公開規格+真檔對照）：
    #    frm_design_props_alpha / frm_font_field_order /
    #    frx_offset_monotonic / code_string_literals_closed /
    #    frm_attribute_boolean_values
    ('''        target_vb6 = (parsed["version"] == "5.00")''',
     '''        # 第三十四輪 C 往返擴項（真 designer FRM 13 檔 220
        # 區塊字母序、fileformats.org Font 七欄序、FRX 參照
        # designer 循序寫出、VB 字串字面值不得跨行、Attribute
        # 布林 True/False；IDE 實開未測）
        _alpha_stack = []
        _frx_offs = []
        for _ln in ftext.split("\\n"):
            _s = _ln.strip()
            if _s.startswith("BeginProperty"):
                _alpha_stack.append(None)  # Font 欄序非字母序
                continue
            if re.match(r"Begin\\s+\\S+\\s+\\S+\\s*$", _s):
                _alpha_stack.append([])
                continue
            if _s in ("End", "EndProperty"):
                if _alpha_stack:
                    _props = _alpha_stack.pop()
                    if _props is not None and len(_props) >= 2:
                        chk("frm_design_props_alpha",
                            _props == sorted(_props,
                                             key=str.lower))
                continue
            _pm2 = re.match(r"([A-Za-z_]\\w*)\\s*=", _s)
            if _pm2 and _alpha_stack and _alpha_stack[-1] is not None:
                _alpha_stack[-1].append(_pm2.group(1))
            _fm2 = re.search(r'\\.frx":([0-9A-Fa-f]+)', _s, re.I) or \\
                re.search(r"\\.FRX:([0-9A-Fa-f]+)", _s)
            if _fm2:
                _frx_offs.append(int(_fm2.group(1), 16))
        for _fm3 in re.finditer(
                r"BeginProperty Font[^\\n]*\\n(.*?)\\n\\s*EndProperty",
                ftext, re.S):
            chk("frm_font_field_order",
                re.findall(r"(?m)^\\s*(\\w+)\\s*=", _fm3.group(1))
                == ["Name", "Size", "Charset", "Weight",
                    "Underline", "Italic", "Strikethrough"])
        if _frx_offs:
            chk("frx_offset_monotonic",
                _frx_offs == sorted(_frx_offs))
        for _am2 in re.finditer(
                r"(?m)^Attribute (VB_GlobalNameSpace|VB_Creatable|"
                r"VB_PredeclaredId|VB_Exposed) = (\\S+)\\s*$", ftext):
            chk("frm_attribute_boolean_values",
                _am2.group(2) in ("True", "False"))
        chk("code_string_literals_closed",
            _exp_string_literals_closed(ftext))
        target_vb6 = (parsed["version"] == "5.00")''', 1),

    # 5b. BAS 字串字面值閉合檢查 + helper
    ('''            chk("bas_proc_balance", _subs == _ends)''',
     '''            chk("bas_proc_balance", _subs == _ends)
            chk("code_string_literals_closed",
                _exp_string_literals_closed(_bt))''', 1),
    ('''def parse_exported_project(out_dir):''',
     '''def _exp_string_literals_closed(text):
    """每行 VB 字串字面值閉合（字串不得跨行；註解 ' 後不計、
    字串內 "" 為跳脫）。行界僅 \\n（0x85 等 latin1 byte 不是
    行界，勿用 splitlines）。"""
    for ln in text.split("\\n"):
        in_str = False
        i = 0
        while i < len(ln):
            c = ln[i]
            if in_str:
                if c == '"':
                    if ln[i + 1:i + 2] == '"':
                        i += 2
                        continue
                    in_str = False
            elif c == '"':
                in_str = True
            elif c == "'":
                break
            i += 1
        if in_str:
            return False
    return True


def parse_exported_project(out_dir):''', 1),

    # 6. VB5/VB6 轉介體驗：referral_url 結構欄位、delay-load
    #    import 辨識、文字 FRM VERSION 5.00 / VBP 轉介、VB4 明示
    ('''def vb56_referral_text(vb_version):
    """VB5/VB6 轉介文字；非 VB5/VB6 回 None。"""
    if vb_version not in (5, 6):
        return None
    return (f"此檔案為 VB{vb_version} 程式，本解碼器僅支援 "
            "VB1/VB2/VB3；可用張書維的 VB6 反編譯器處理："
            + VB6_DECOMPILER_REPO)''',
     '''def vb56_referral_text(vb_version):
    """VB5/VB6 轉介文字；非 VB5/VB6 回 None。"""
    if vb_version not in (5, 6):
        return None
    return (f"此檔案為 VB{vb_version} 程式，本解碼器僅支援 "
            "VB1/VB2/VB3；可用張書維的 VB6 反編譯器處理："
            + VB6_DECOMPILER_REPO)


def vb56_referral_url(vb_version):
    """VB5/VB6 轉介網址（結構欄位，供 GUI 複製/開啟）；
    非 VB5/VB6 回 None。第三十四輪 C。"""
    return VB6_DECOMPILER_REPO if vb_version in (5, 6) else None


def _vb_runtime_version(import_names):
    """import 名清單 -> (VB 版本, runtime DLL 名) 或 (None, None)。
    名稱正規化：去路徑、去 .DLL 後綴差異、大小寫不分
    （第三十四輪 C：delay-load/無後綴 import 亦辨識）。"""
    norm = {}
    for name in import_names or []:
        base = re.split(r"[\\\\/]", str(name))[-1].upper()
        norm[base] = name
        if base.endswith(".DLL"):
            norm[base[:-4]] = name
    for dll, ver in (("MSVBVM60", 6), ("MSVBVM50", 5),
                     ("VB40032", 4), ("VB40016", 4)):
        if dll in norm:
            return ver, norm[dll]
    return None, None''', 1),

    # 6b. _scan_pe 加 delay-load import（data directory 13）
    ('''    if dd_base + 16 <= len(data):
        imp_rva, _imp_size = struct.unpack_from("<II", data, dd_base + 8)''',
     '''    delay_imports = []
    if dd_base + 13 * 8 + 8 <= len(data):
        # 第三十四輪 C：delay-load import 目錄（index 13），
        # ImgDelayDescr 32B，szName 在 +4（RVA 或 VA，attributes
        # bit0 決定；VA 形以 image base 還原，取不到不猜）
        _d_rva, _d_size = struct.unpack_from(
            "<II", data, dd_base + 13 * 8)
        _img_base = 0
        _ib_off = opt + (24 if is64 else 28)
        if _ib_off + (8 if is64 else 4) <= len(data):
            _img_base = struct.unpack_from(
                "<Q" if is64 else "<I", data, _ib_off)[0]
        _p = rva_to_off(_d_rva) if _d_rva else None
        _guard = 0
        while _p is not None and _p + 32 <= len(data) and _guard < 256:
            _guard += 1
            _attrs, _name_rva = struct.unpack_from("<II", data, _p)
            if not _attrs and not _name_rva:
                break
            _nr = _name_rva if _attrs & 1 else \\
                (_name_rva - _img_base if _img_base else None)
            _no = rva_to_off(_nr) if _nr else None
            if _no is not None:
                _end = data.find(b"\\x00", _no)
                if _end > _no:
                    delay_imports.append(data[_no:_end].decode(
                        "latin1", "replace"))
            _p += 32
    if dd_base + 16 <= len(data):
        imp_rva, _imp_size = struct.unpack_from("<II", data, dd_base + 8)''', 1),
    ('''    return {"machine": machine, "is_dll": bool(characteristics & 0x2000),
            "is64": is64, "sections": [s["name"] for s in sections],
            "imports": imports}''',
     '''    return {"machine": machine, "is_dll": bool(characteristics & 0x2000),
            "is64": is64, "sections": [s["name"] for s in sections],
            "imports": imports, "delay_imports": delay_imports}''', 1),

    # 6c. scan_format_bytes：referral_url 欄位 + 文字 FRM/VBP +
    #     delay import 判定 + VB4 明示
    ('''           "packers": [], "upx_info": None, "upx_error": None,
           "unpacked_scan": None, "referral": None,''',
     '''           "packers": [], "upx_info": None, "upx_error": None,
           "unpacked_scan": None, "referral": None,
           "referral_url": None,''', 1),
    ('''                out["vb_version"] = _sub["vb_version"]
                out["code_kind"] = _sub["code_kind"]
                out["referral"] = _sub.get("referral")
        except Exception as _exc:
            out["evidence"].append(f"MS 解壓失敗：{_exc}")''',
     '''                out["vb_version"] = _sub["vb_version"]
                out["code_kind"] = _sub["code_kind"]
                out["referral"] = _sub.get("referral")
                out["referral_url"] = _sub.get("referral_url")
        except Exception as _exc:
            out["evidence"].append(f"MS 解壓失敗：{_exc}")''', 1),
    ('''    head = data[:64].decode("latin1", "replace")
    if head.lstrip().startswith("VERSION") and "Begin " in \\
            data[:4096].decode("latin1", "replace"):
        out.update(format="text-frm", code_kind="form-design-only")
        out["evidence"].append("文字 FRM（VERSION/Begin）")
        return out''',
     '''    head = data[:64].decode("latin1", "replace")
    if head.lstrip().startswith("VERSION") and "Begin " in \\
            data[:4096].decode("latin1", "replace"):
        out.update(format="text-frm", code_kind="form-design-only")
        out["evidence"].append("文字 FRM（VERSION/Begin）")
        # 第三十四輪 C：VERSION 5.00 為 VB5/VB6 designer 表單，
        # 明示轉介（表單本身已是文字原始碼，轉介供專案層處理）
        _vm = re.match(r"\\s*VERSION\\s+(\\d+)\\.(\\d+)", head)
        if _vm and int(_vm.group(1)) >= 5:
            # VERSION 5.00 為 VB5/VB6 共同 designer 格式，
            # 無法區分版本，vb_version 不假定、轉介文字明示
            out["evidence"].append(
                f"VERSION {_vm.group(1)}.{_vm.group(2)}"
                "（VB5/VB6 designer 格式，版本未區分）")
            out["referral"] = (
                "此檔案為 VB5/VB6 designer 表單（VERSION 5.00，"
                "VB5/VB6 同格式未區分），本解碼器僅支援 "
                "VB1/VB2/VB3；可用張書維的 VB6 反編譯器處理："
                + VB6_DECOMPILER_REPO)
            out["referral_url"] = VB6_DECOMPILER_REPO
        elif _vm:
            out["vb_version"] = 3 if _vm.group(1) == "2" else None
        return out
    if ext == ".vbp" or head.lstrip().startswith("Type="):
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
            return out''', 1),
    ('''        upper = [s.upper() for s in pe["imports"]]
        for dll, ver in (("MSVBVM60.DLL", 6), ("MSVBVM50.DLL", 5),
                         ("VB40032.DLL", 4), ("VB40016.DLL", 4)):
            if dll in upper:
                out["vb_version"] = ver
                out["code_kind"] = "vb5/6 未判定 native/p-code（無樣本）" \\
                    if ver >= 5 else "p-code（VB4 runtime 架構）"
                out["evidence"].append(f"import {dll}")
                out["referral"] = vb56_referral_text(ver)
                break''',
     '''        _ver, _dll = _vb_runtime_version(
            pe["imports"] + pe.get("delay_imports", []))
        if _ver:
            out["vb_version"] = _ver
            out["code_kind"] = "vb5/6 未判定 native/p-code（無樣本）" \\
                if _ver >= 5 else "p-code（VB4 runtime 架構）"
            _via = ("delay-load import" if _dll in
                    pe.get("delay_imports", []) and
                    _dll not in pe["imports"] else "import")
            out["evidence"].append(f"{_via} {_dll}")
            out["referral"] = vb56_referral_text(_ver)
            out["referral_url"] = vb56_referral_url(_ver)
            if _ver == 4:
                out["evidence"].append(
                    "VB4 本解碼器未支援；VB6 反編譯器是否支援 "
                    "VB4 未驗證，不轉介宣稱")''', 1),
    ('''                    out["vb_version"] = _sub["vb_version"]
                    out["code_kind"] = _sub["code_kind"]
                    out["referral"] = _sub.get("referral")
                    out["imports"] = _sub["imports"]''',
     '''                    out["vb_version"] = _sub["vb_version"]
                    out["code_kind"] = _sub["code_kind"]
                    out["referral"] = _sub.get("referral")
                    out["referral_url"] = _sub.get("referral_url")
                    out["imports"] = _sub["imports"]''', 1),

    # 6d. analyze_pe_dll_bytes referral_url + delay/正規化判定
    ('''    upper_imports = [s.upper() for s in pe["imports"]]
    vb_version = None
    for dll, ver in (("MSVBVM60.DLL", 6), ("MSVBVM50.DLL", 5),
                     ("VB40032.DLL", 4)):
        if dll in upper_imports:
            vb_version = ver
            break''',
     '''    _scan = _scan_pe(data) or {}
    vb_version, _rt_dll = _vb_runtime_version(
        pe["imports"] + _scan.get("delay_imports", []))''', 1),
    ('''            "referral": vb56_referral_text(vb_version),''',
     '''            "referral": vb56_referral_text(vb_version),
            "referral_url": vb56_referral_url(vb_version),''', 1),
]

GUI = [
    # GUI 轉介體驗：精確版本、VB4 明示、複製網址按鈕
    ('''def vb56_referral_for_path(exe_path):''',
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
    return None, None, None


def vb4_for_path(exe_path):
    """VB4 辨識（第三十四輪 C）：回 True/False。VB4 未支援且
    VB6 反編譯器支援與否未驗證，訊息明示不假轉介。"""
    try:
        if not exe_path or not os.path.isfile(exe_path):
            return False
        return core.scan_format(exe_path).get("vb_version") == 4
    except Exception:
        return False


def vb56_referral_for_path(exe_path):''', 1),
    ('''    name = os.path.basename(exe_path or "（未命名檔案）")
    referral = vb56_referral_for_path(exe_path)
    if referral:
        return f"「{name}」是 VB5/VB6 程式。\\n\\n" + referral''',
     '''    name = os.path.basename(exe_path or "（未命名檔案）")
    ver56, referral, _url = vb56_scan_for_path(exe_path)
    if referral:
        _vt = f"VB{ver56}" if ver56 else "VB5/VB6"
        return f"「{name}」是 {_vt} 程式。\\n\\n" + referral
    if vb4_for_path(exe_path):
        return (f"「{name}」是 VB4 程式。\\n\\n"
                "本解碼器僅支援 VB1/VB2/VB3；VB4 未支援，"
                "張書維的 VB6 反編譯器是否支援 VB4 未驗證，"
                "不假轉介。")''', 1),
    # 狀態列複製網址按鈕
    ('''        self.status_label = ttk.Label(bar, text="")
        self.status_label.pack(side="left", fill="x", expand=True)''',
     '''        self.status_label = ttk.Label(bar, text="")
        self.status_label.pack(side="left", fill="x", expand=True)
        # 第三十四輪 C：VB5/VB6 轉介網址複製（狀態列長網址
        # 不可選取，改按鈕複製到剪貼簿；無轉介時停用）
        self.referral_url = None
        self.referral_btn = ttk.Button(
            bar, text="複製 VB6 反編譯器網址",
            command=self._copy_referral_url, state="disabled")
        self.referral_btn.pack(side="right", padx=(8, 0))''', 1),
    ('''    def set_status(self, text):
        self.status_label.configure(text=text)''',
     '''    def set_status(self, text):
        self.status_label.configure(text=text)

    def _copy_referral_url(self):
        if not self.referral_url:
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(self.referral_url)
        self.set_status(f"已複製轉介網址：{self.referral_url}")''', 1),
    # set_exe 精確版本 + 按鈕狀態
    ('''        referral = None if ver else vb56_referral_for_path(path)
        ver_text = f"VB{ver}（{vb_runtime}）" if ver else \\
            ("VB5/VB6" if referral else "非 VB1/VB2/VB3")''',
     '''        ver56, referral, referral_url = (None, None, None) \\
            if ver else vb56_scan_for_path(path)
        self.referral_url = referral_url
        if hasattr(self, "referral_btn"):
            self.referral_btn.configure(
                state="normal" if referral_url else "disabled")
        ver_text = f"VB{ver}（{vb_runtime}）" if ver else \
            ((f"VB{ver56}" if ver56 else "VB5/VB6")
             if referral else "非 VB1/VB2/VB3")''', 1),
]

DEC.append((
    """                "token 格式仍未解（v33-C bit-LZSS/LZW/RLE/"
                "DEFLATE 網格皆不符，見 report）",""",
    """                "token 格式仍未解（v33-C bit-LZSS/LZW/RLE/"
                "DEFLATE、v34-C flag-byte LZSS/LZ4/Snappy/"
                "LZNT1 網格皆不符，見 report）；v34-C 統計校正："
                "seg2 order-1 條件熵與同直方圖洗牌基線無異"
                "（5.650 vs 5.664），byte 對序列結構無證據，"
                "v33「非加密」推定對 seg2 撤回；seg3 條件熵"
                "顯著低於洗牌（4.052 vs 4.662）且尾段週期"
                "重複，序列結構證實",""", 1))

DEC.append((
    """    if module is not None:
        lines.append("")
        lines.extend(_exp_code_lines(module, stats))
    stats.forms += 1""",
    """    if module is not None:
        lines.append("")
        lines.extend(_exp_code_lines(module, stats))
    # 第三十四輪 C：字母序排序後 FRX 參照出現序改變，依出現序
    # 重排 FRX 記錄並改寫 offset，使參照 offset 單調遞增
    # （designer 循序寫入形式；記錄內容不變）
    lines = _exp_remap_frx(lines, frx)
    stats.forms += 1""", 1))
DEC.append((
    """def _exp_sort_design_lines(prop_lines):""",
    """def _exp_remap_frx(lines, frx):
    \"\"\"依 FRM 內 FRX 參照出現序重排 frx 記錄、改寫 offset。
    未被參照的記錄附於尾端（覆蓋不遺失）。回新 lines。\"\"\"
    if not frx.data or not frx.entries:
        return lines
    pat = re.compile("(" + re.escape(frx.filename) +
                     r'\"?:)([0-9A-Fa-f]+)', re.I)
    order = []
    for ln in lines:
        for m in pat.finditer(ln):
            off = int(m.group(2), 16)
            if off not in order:
                order.append(off)
    by_off = {e["offset"]: e for e in frx.entries}
    if any(off not in by_off for off in order):
        return lines  # 參照與記錄表不一致時不動（保守）
    new_data = bytearray()
    new_off = {}
    for off in order + [e["offset"] for e in frx.entries
                        if e["offset"] not in order]:
        e = by_off[off]
        new_off[off] = len(new_data)
        new_data += frx.data[off:off + e["record_bytes"]]
        e["offset"] = new_off[off]
    frx.data = new_data
    frx.entries.sort(key=lambda e: e["offset"])
    return [pat.sub(lambda m: "%s%04X" % (
        m.group(1), new_off[int(m.group(2), 16)]), ln)
        for ln in lines]


def _exp_sort_design_lines(prop_lines):""", 1))

DEC.append((
    """                    chk("frm_string_value_format", _closed and (
                        not _rest or _rest.startswith("'")
                        or _rest.startswith(":")
                        or _rest in ("& _", "_")))""",
    """                    # v34-C: 字串串接 \"...\" & Chr$(n) & \"...\"
                    # 為合法 VB（SCHNEEM 證據），rest 以 & 起始放行
                    chk("frm_string_value_format", _closed and (
                        not _rest or _rest.startswith("'")
                        or _rest.startswith(":")
                        or _rest.startswith("&")
                        or _rest in ("& _", "_")))""", 1))

if __name__ == "__main__":
    patch("vb1_decoder.py", DEC)
    patch("vb1_gui.py", GUI)
