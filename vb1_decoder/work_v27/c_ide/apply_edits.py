#!/usr/bin/env python3
"""v27-C IDE 格式修正套用到副本 vb1_decoder.py（精確替換，計數驗證）。"""
import os, sys
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vb1_decoder.py")
src = open(P, encoding="utf-8").read()
orig = src
def rep(old, new, n=1):
    global src
    c = src.count(old)
    assert c == n, f"count {c} != {n} for {old[:80]!r}"
    src = src.replace(old, new)

# --- A. Shortcut 代碼表更正（MenuAccelConstants，F10 不存在）---
rep('''def _fp_shortcut_name(code):
    """Shortcut code → 名稱（推定表；語料實測 code 見 report）。"""
    if not code:
        return None
    if 1 <= code <= 26:
        return "Ctrl+" + chr(ord("A") + code - 1)
    if 27 <= code <= 38:
        return f"F{code - 26}"
    if 39 <= code <= 50:
        return f"Ctrl+F{code - 38}"
    if 51 <= code <= 62:
        return f"Shift+F{code - 50}"
    if 63 <= code <= 74:
        return f"Shift+Ctrl+F{code - 62}"
    return {75: "Ctrl+Ins", 76: "Shift+Ins", 77: "Del",
            78: "Shift+Del", 79: "Alt+Bksp"}.get(
                code, f"code{code}（未解）")''',
'''def _fp_shortcut_name(code):
    """Shortcut code → 名稱。代碼表依公開 MenuAccelConstants
    （vbMenuAccelCtrlA=1..CtrlZ=26、F1=27..F9=35、F11=36、
    F12=37、Ctrl+F1=38..Ctrl+F12=48、Shift+F1=49..59、
    Shift+Ctrl+F1=60..70、Ctrl+Ins=71、Shift+Ins=72、Del=73、
    Shift+Del=74、Alt+Bksp=75；F10 系列不存在）。
    第二十七輪 C 更正：舊表誤含 F10（F12=38、Shift+F1=51、
    最大 79），36 以上標籤全數偏移。串流碼與此表一致為推定
    （27..35 有 rodent F1/F2/F3 等語料子集支持）。"""
    if not code:
        return None
    if 1 <= code <= 26:
        return "Ctrl+" + chr(ord("A") + code - 1)
    fkeys = (1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12)
    for base, prefix in ((27, ""), (38, "Ctrl+"), (49, "Shift+"),
                         (60, "Shift+Ctrl+")):
        if base <= code < base + 11:
            return f"{prefix}F{fkeys[code - base]}"
    return {71: "Ctrl+Ins", 72: "Shift+Ins", 73: "Del",
            74: "Shift+Del", 75: "Alt+Bksp"}.get(
                code, f"code{code}（未解）")


def _exp_shortcut_token(code):
    """Shortcut code → 文字 FRM 正規 token（公開 FRM 範例：
    Ctrl+字母 ^X、F 鍵 {F3}、Ctrl+F ^{F3}、Shift+F +{F3}、
    Shift+Ctrl+F +^{F3}、Ctrl+Ins ^{INSERT}、Shift+Ins
    +{INSERT}、Del {DEL}、Shift+Del +{DEL}、Alt+Bksp
    %{BKSP}）。未知碼回 None（不捏造設計屬性行）。
    第二十七輪 C：舊版誤寫數值 Shortcut = 28，FRM 格式
    無此表示（IDE 實開未測，僅格式層級更正）。"""
    if not code or not isinstance(code, int):
        return None
    if 1 <= code <= 26:
        return "^" + chr(ord("A") + code - 1)
    fkeys = (1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12)
    for base, prefix in ((27, ""), (38, "^"), (49, "+"),
                         (60, "+^")):
        if base <= code < base + 11:
            return "%s{F%d}" % (prefix, fkeys[code - base])
    return {71: "^{INSERT}", 72: "+{INSERT}", 73: "{DEL}",
            74: "+{DEL}", 75: "%{BKSP}"}.get(code)''')

# A2. Menu prop8 直接具名路徑改 token
rep('''            else:
                lines.append(f"Shortcut = {val}   "
                             "' [inferred: Menu prop8 Shortcut "
                             "code]")
                stats.exported_named += 1''',
'''            else:
                _tok = _exp_shortcut_token(val)
                if _tok:
                    lines.append(f"Shortcut = {_tok}   "
                                 "' [inferred: Menu prop8 "
                                 "Shortcut code]")
                    stats.exported_named += 1
                else:
                    stats.exported_comment += 1
                    lines.append(f"' [unresolved] Shortcut code "
                                 f"{val} (no FRM token)")''')

# A3. menu dict 路徑改 token
rep('''        if menu.get("shortcut_code") and "Shortcut" not in emitted:
            # 第二十五輪 B：Shortcut 數值即 FRM 正規表示
            # （代碼對映 1=Ctrl+A..26=Ctrl+Z、27=F1..），
            # 計具名匯出不再計註解。
            _emit("Shortcut",
                  f"Shortcut = {menu['shortcut_code']}"
                  f"   ' [{menu.get('shortcut')}]")
            stats.parsed_props += 1
            stats.exported_named += 1''',
'''        if menu.get("shortcut_code") and "Shortcut" not in emitted:
            # 第二十七輪 C 更正：FRM Shortcut 為文字 token
            # （^X/{F3}/+{F3} 等），非數值；代碼表依公開
            # MenuAccelConstants（F10 不存在，最大 75）。
            _tok = _exp_shortcut_token(menu["shortcut_code"])
            stats.parsed_props += 1
            if _tok and _emit("Shortcut",
                              f"Shortcut = {_tok}"
                              f"   ' [{menu.get('shortcut')}]"):
                stats.exported_named += 1
            elif not _tok:
                stats.exported_comment += 1
                lines.append(
                    f"' [unresolved] Shortcut code "
                    f"{menu['shortcut_code']} (no FRM token)")''')

# --- B. BAS VB6 Attribute 首行 ---
rep('''        lines = ["' [exported by vb1_decoder v22-E: pseudo-Basic,"
                 " not original source]"]
        if generated:
            lines.append("' [generated-name] module name not recovered"
                         f" (segment/rcdata {m.get('segment')}"
                         f"/{m.get('rcdata_id')})")
        if target_vb6:
            lines.append(f'Attribute VB_Name = "{base}"')''',
'''        # 第二十七輪 C：VB6 .bas 以 Attribute VB_Name 為首行
        # （公開格式：標準模組首行即 Attribute，註解在其後）；
        # 舊版註解在 Attribute 之前，與設計器寫出形狀不符。
        lines = []
        if target_vb6:
            lines.append(f'Attribute VB_Name = "{base}"')
        lines.append("' [exported by vb1_decoder v22-E: pseudo-Basic,"
                     " not original source]")
        if generated:
            lines.append("' [generated-name] module name not recovered"
                         f" (segment/rcdata {m.get('segment')}"
                         f"/{m.get('rcdata_id')})")''')

# --- C. VBP 完整設計器欄位 ---
rep('''        if first_form:
            vbp += [f'IconForm="{first_form}"',
                    f'Startup="{first_form}"']
        vbp += ['HelpFile=""', f'Title="{proj}"',
                f'ExeName32="{exe_name}"', f'Name="{proj}"',
                'HelpContextID="0"', 'CompatibleMode="0"',
                "MajorVer=1", "MinorVer=0", "RevisionVer=0",
                "AutoIncrementVer=0"]''',
'''        if first_form:
            vbp += [f'IconForm="{first_form}"',
                    f'Startup="{first_form}"']
        # 第二十七輪 C：補齊 VB6 設計器常寫欄位與順序
        # （Command32 在 ExeName32/Name 之間；其後
        # ServerSupportFiles/編譯選項/StartMode 等與
        # [MS Transaction Server] 區段，值皆設計器預設；
        # 公開 VBP 範例對照，IDE 實開未測）。
        vbp += ['HelpFile=""', f'Title="{proj}"',
                f'ExeName32="{exe_name}"', 'Command32=""',
                f'Name="{proj}"',
                'HelpContextID="0"', 'CompatibleMode="0"',
                "MajorVer=1", "MinorVer=0", "RevisionVer=0",
                "AutoIncrementVer=0", "ServerSupportFiles=0",
                "CompilationType=0", "OptimizationType=0",
                "FavorPentiumPro(tm)=0", "CodeViewDebugInfo=0",
                "NoAliasing=0", "BoundsCheck=0",
                "OverflowCheck=0", "FlPointCheck=0",
                "FDIVCheck=0", "UnroundedFP=0", "StartMode=0",
                "Unattended=0", "Retained=0",
                "ThreadPerObject=0", "MaxNumberOfThreads=1",
                "[MS Transaction Server]", "AutoRefresh=1"]''')

# --- D. FRX caption-string $ 前綴（VB6）---
rep('''    def _ref(self, off):
        if self.target_vb6:
            return '"%s":%04X' % (self.filename, off)
        return "%s:%04X" % (self.filename, off)''',
'''    def _ref(self, off, dollar=False):
        if self.target_vb6:
            # 第二十七輪 C：VB6 字串型 FRX 參照帶 $ 前綴
            # （Caption/ToolTipText = $"Form1.frx":0000，
            # 公開 FRM 範例）；圖片/Text/List/ItemData 不帶。
            return '%s"%s":%04X' % ("$" if dollar else "",
                                    self.filename, off)
        return "%s:%04X" % (self.filename, off)''')
rep('''    def _add_record(self, record, kind, cls, prop_name, fmt,
                    payload_bytes):
        off = len(self.data)
        self.data += record
        self.entries.append({"offset": off, "bytes": payload_bytes,
                             "record_bytes": len(record),
                             "record_kind": kind, "class": cls,
                             "property": prop_name, "format": fmt})
        return self._ref(off)''',
'''    def _add_record(self, record, kind, cls, prop_name, fmt,
                    payload_bytes):
        off = len(self.data)
        self.data += record
        self.entries.append({"offset": off, "bytes": payload_bytes,
                             "record_bytes": len(record),
                             "record_kind": kind, "class": cls,
                             "property": prop_name, "format": fmt})
        return self._ref(off, dollar=(kind == "caption-string"))''')

# D2. 往返 regex 接受 $ 並記錄（子字串替換避跳脫）
assert src.count(r"=\s*(?:") == 1, src.count(r"=\s*(?:")
src = src.replace(r"=\s*(?:", r"=\s*(\$)?(?:", 1)
rep('''        for m in _EXP_FRX_REF_RE.finditer(ftext):
            prop = m.group(1)
            frx_name = m.group(2) or m.group(4)
            offset = int(m.group(3) or m.group(5), 16)
            quoted = m.group(2) is not None
            chk("frx_ref_quoting", quoted == target_vb6)''',
'''        for m in _EXP_FRX_REF_RE.finditer(ftext):
            prop = m.group(1)
            dollar = m.group(2) is not None
            frx_name = m.group(3) or m.group(5)
            offset = int(m.group(4) or m.group(6), 16)
            quoted = m.group(3) is not None
            chk("frx_ref_quoting", quoted == target_vb6)
            # 第二十七輪 C：$ 前綴僅 VB6 字串型記錄
            # （caption-string）；Text/圖片/List 不帶。
            _is_str_kind = not (
                prop in ("Picture", "Icon", "DragIcon")
                or re.search(r"Picture|Icon|Bitmap|^Pic", prop)
                or prop in ("Text", "List", "ItemData"))
            chk("frx_string_dollar_prefix",
                dollar == (target_vb6 and _is_str_kind))''')

# --- E. parse_exported_project: VBP meta 接受 (tm)/區段 ---
rep('''            m = re.match(r"(\\w+)=(.*)$", ln)
            if m:
                meta[m.group(1)] = m.group(2).strip().strip('"')''',
'''            if ln.startswith("[") and ln.endswith("]"):
                continue  # [MS Transaction Server] 區段標頭
            m = re.match(r"([\\w()]+)=(.*)$", ln)
            if m:
                meta[m.group(1)] = m.group(2).strip().strip('"')''')

# --- F. 非有限浮點不具名匯出 + FontSize 整數化 ---
rep('''    if isinstance(val, float):
        return repr(val), "named"''',
'''    if isinstance(val, float):
        if val != val or val in (float("inf"), float("-inf")):
            return None, "comment"  # 非有限值無 VB 數值表示
        return repr(val), "named"''')
rep('''                lines.append(f"   Name = {_exp_fmt_str(fname)}")
                lines.append(f"   Size = {fsize!r}")''',
'''                lines.append(f"   Name = {_exp_fmt_str(fname)}")
                lines.append("   Size = %s" % _exp_fmt_num(fsize))''')
rep('''                _emit("FontSize", f"FontSize = {fsize!r}")''',
'''                _emit("FontSize",
                      f"FontSize = {_exp_fmt_num(fsize)}")''')
# 新增 _exp_fmt_num（放在 _exp_fmt_str 後）
rep('''def _exp_fmt_value(version, cls, pid, name, val):''',
'''def _exp_fmt_num(v):
    """數值格式化：整數值浮點寫整數（設計器 Size = 12，
    非 12.0）；其餘 repr。"""
    if isinstance(v, float) and v == int(v) and abs(v) < 1e15:
        return str(int(v))
    return repr(v)


def _exp_fmt_value(version, cls, pid, name, val):''')

open(P, "w", encoding="utf-8").write(src)
print("edits ok, delta bytes", len(src) - len(orig))
