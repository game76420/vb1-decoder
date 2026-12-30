#!/usr/bin/env python3
"""strict_checker_v32 -> v33：新增 7 種檢查（依據 193 支稽核
+ 公開規格 fileformats.org VB6 forms/projects、PRONOM MAK
簽名、真 MAK ATT.MAK 尾段）。IDE 實開未測。"""
def sub(old, new, cnt=1):
    s = open("strict_checker_v33.py", encoding="utf-8").read()
    assert s.count(old) == cnt, (s.count(old), old[:70])
    open("strict_checker_v33.py", "w", encoding="utf-8").write(
        s.replace(old, new))
    print("OK", old[:60].replace("\n", "\\n"))

sub('"""匯出專案嚴格結構檢查器（v32-C 版，143 種：',
    '"""匯出專案嚴格結構檢查器（v33-C 版，150 種：v33 擴項'
    '設計段無獨立註解行（搬移至程式碼段）、FRX offset 至少'
    '4 位 hex、顏色 &H8位&、VBP Type 首行、MAK meta 尾段'
    '連續五欄、Attribute 值格式、Object GUID 大寫；依據 '
    '193 支稽核（顏色 12,146/12,146、FRX offset '
    '3,081/3,081、VBP Type 首行 64/64、MAK 尾段 '
    '129/129、Attribute 1,800/1,800）+ fileformats.org '
    '公開規格。IDE 實開未測。\n（v32-C 版，143 種：')

# VBP Type 首行 + MAK 尾段連續（專案檔層）
sub('''    chk("project_crlf",_lines_crlf(raw),f"{pf} not CRLF")''',
    '''    chk("project_crlf",_lines_crlf(raw),f"{pf} not CRLF")
    _plines=[ln.strip() for ln in raw.decode("latin1").splitlines() if ln.strip()]
    if is_vbp:
        # v33-C: VBP 首行 Type=（公開範例一致，64/64 稽核）
        chk("vbp_type_first_line",
            bool(_plines) and _plines[0].startswith("Type="),
            pf+" first line "+(_plines[0] if _plines else ""))
    else:
        # v33-C: MAK meta 尾段連續五欄（真檔 ATT.MAK 形式；
        # PRONOM 簽名 ProjWinSize/ProjWinShow/IconForm 順序）
        chk("mak_meta_tail_consecutive",
            [ln.split("=")[0] for ln in _plines[-5:]]==
            ["ProjWinSize","ProjWinShow","IconForm","Title","ExeName"],
            pf+" tail "+str(_plines[-5:]))''')

# 顏色 &H8位&（color_prop_format 旁）
sub('''                    if _is_const:
                        chk("frm_color_const_defined",''',
    '''                    if _v0.startswith("&H"):
                        # v33-C: 顏色 &H00FFFFFF& 形式（fileformats
                        # 公開規格；12,146/12,146 稽核）
                        chk("color_hex_8digit_ampersand",
                            bool(re.fullmatch(r"&H[0-9A-F]{8}&",_v0)),
                            f"{fname} {prop}={_v0[:30]}")
                    if _is_const:
                        chk("frm_color_const_defined",''')

# FRX offset 至少 4 位 + 設計段無獨立註解 + Attribute 值格式
# + Object GUID 大寫（FRM 層，frx_offset_hex_uppercase 旁）
sub('''        for _hm in re.finditer(r"\\.frx\\"?\\s*:\\s*([0-9A-Fa-f]+)",text,re.I):
            chk("frx_offset_hex_uppercase",
                _hm.group(1)==_hm.group(1).upper(),
                fname+" frx offset "+_hm.group(1))''',
    '''        for _hm in re.finditer(r"\\.frx\\"?\\s*:\\s*([0-9A-Fa-f]+)",text,re.I):
            chk("frx_offset_hex_uppercase",
                _hm.group(1)==_hm.group(1).upper(),
                fname+" frx offset "+_hm.group(1))
            # v33-C: FRX offset 至少 4 位 hex（fileformats 公開
            # 規格；3,081/3,081 稽核）
            chk("frx_offset_min4_digits",len(_hm.group(1))>=4,
                fname+" frx offset short "+_hm.group(1))
        # v33-C: 設計段（VERSION..root End）無獨立註解行；
        # designer 設計段僅 Begin/End/BeginProperty/屬性行，
        # 註解搬移至程式碼段（每 FRM 計 1 項）
        _ddepth=0; _design_comment=False; _seen_begin=False
        for _ln in flines:
            _s=_ln.strip()
            if _s.startswith("Begin ") or _s.startswith("BeginProperty"):
                _seen_begin=True; _ddepth+=1; continue
            if _s in ("End","EndProperty"):
                _ddepth-=1
                if _seen_begin and _ddepth==0: break
                continue
            if _s.startswith("'"):
                _design_comment=True; break
        chk("frm_no_design_comment_lines",not _design_comment,
            fname+" standalone comment in design section")
        for _am2 in re.finditer(r"(?m)^Attribute .*$",text):
            chk("frm_attribute_value_format",
                bool(re.fullmatch(
                    r'Attribute VB_(Name = "[^"]+"|'
                    r'GlobalNameSpace = False|Creatable = False|'
                    r'PredeclaredId = True|Exposed = False)',
                    _am2.group(0).strip())),
                fname+" "+_am2.group(0)[:70])
        for _om3 in re.finditer(r'(?m)^Object = "\\{([0-9A-Fa-f-]{36})\\}',text):
            chk("frm_object_guid_uppercase",
                _om3.group(1)==_om3.group(1).upper(),
                fname+" Object GUID "+_om3.group(1))''')
print("done")

# 無表單專案（PLAYNOW）：IconForm 僅有表單時要求；
# project_forms_nonempty 改表單或模組非空
sub('''    chk("project_forms_nonempty",len(form_files)>0)''',
    '''    chk("project_forms_nonempty",len(form_files+bas_files)>0)  # v33-C 無表單模組型專案合法 (PLAYNOW)''')
sub('''        for k in ("Type","Name","Startup","IconForm","Title","ExeName32"):''',
    '''        for k in ("Type","Name","Startup","Title","ExeName32") + (("IconForm",) if form_files else ()):  # v33-C''')
# Value 字串型 VBX（Init 控制項 Application/Parameter/Value/
# Filename 皆字串，PrintSwitch/VidSwitch 證據）不套數值檢查
sub('''                if prop in ("Interval","MaxLength","HelpContextID",
                            "BackStyle","X1","X2","Y1","Y2","Min",
                            "Max","Value","SmallChange",
                            "LargeChange"):''',
    '''                if prop in ("Interval","MaxLength","HelpContextID",
                            "BackStyle","X1","X2","Y1","Y2","Min",
                            "Max","Value","SmallChange",
                            "LargeChange") and not (
                        prop=="Value" and stack and
                        stack[-1][0]=="Init"):  # v33-C Init.Value 為字串''')
