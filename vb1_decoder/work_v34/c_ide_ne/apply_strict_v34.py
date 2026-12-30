#!/usr/bin/env python3
"""strict checker v33 -> v34：150 -> 157 種。
新增：frm_design_props_alpha（真 designer FRM 13 檔 220 區塊
全字母序）、frm_font_field_order（fileformats Font 七欄序，
稽核 1,148/1,148）、frx_offset_monotonic（732/732 檔）、
code_string_literals_closed（每檔 1 項，80,857 行稽核全閉合）、
mak_meta_quoted（真 MAK 10 檔 Title/ExeName/IconForm 全引號）、
vbp_field_value_format（設計器數值欄不加引號整數，稽核 71/71
每欄）、frm_index_integer（設計段 Index 整數）。
另：frm_boolean_value 擴 Stretch/Sorted/WindowList/
NegotiatePosition；splitlines 改 split("\\n")（0x85 NEL 假行界，
ENCRYP 根因）。IDE 實開未測。"""
import os

p = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 "strict_checker_v34.py")
s = open(p, encoding="utf-8").read()
pairs = [
    ('"""匯出專案嚴格結構檢查器（v33-C 版，150 種：',
     '"""匯出專案嚴格結構檢查器（v34-C 版，157 種：v34 擴項設計屬性'
     '字母序（真 designer FRM 13 檔 220 區塊全字母序）、Font 七欄序、'
     'FRX offset 單調、程式碼字串字面值閉合、MAK meta 引號、VBP '
     '設計器欄值格式、設計段 Index 整數；splitlines 改 split(\\n) '
     '修 0x85 假行界。IDE 實開未測。\n（v33-C 版，150 種：', 1),
    # splitlines 假行界
    ("        flines=text.splitlines()",
     "        flines=text.split(\"\\n\")  # v34-C: 0x85 非行界", 1),
    # boolean 擴充
    ('r"(?m)^\\s*(Enabled|Visible|Checked|Underline|Italic|Strikethrough|AutoSize|WordWrap|MultiLine|Locked|TabStop|Cancel|Default|ClipControls|ControlBox|MaxButton|MinButton)\\s*=\\s*(-?\\d+)\\s*(\'.*)?$"',
     'r"(?m)^\\s*(Enabled|Visible|Checked|Underline|Italic|Strikethrough|AutoSize|WordWrap|MultiLine|Locked|TabStop|Cancel|Default|ClipControls|ControlBox|MaxButton|MinButton|Stretch|Sorted|WindowList|NegotiatePosition)\\s*=\\s*(-?\\d+)\\s*(\'.*)?$"', 1),
    # MAK meta 引號 + VBP 欄值格式（project_meta_quoting 之後）
    ('''    # v25-D: MAK/VBP meta 欄位格式''',
     '''    # v34-C: MAK Title/ExeName/IconForm 引號（真 MAK 10 檔
    # 全引號、ProjWinSize/Show 裸值）；VBP 設計器數值欄
    # （CompilationType 等）不加引號整數（稽核每欄 71/71）
    if not is_vbp:
        for _ln in lines:
            _km2=re.match(r"(Title|ExeName|IconForm)=(.*)$",_ln)
            if _km2:
                chk("mak_meta_quoted",
                    bool(re.fullmatch(r'"[^"]*"',
                                      _km2.group(2).strip())),_ln)
    else:
        for _ln in lines:
            _km2=re.match(r"([\\w()]+)=(.*)$",_ln)
            if _km2 and _km2.group(1) in (
                    "AutoIncrementVer","ServerSupportFiles",
                    "CompilationType","OptimizationType",
                    "FavorPentiumPro(tm)","CodeViewDebugInfo",
                    "NoAliasing","BoundsCheck","OverflowCheck",
                    "FlPointCheck","FDIVCheck","UnroundedFP",
                    "StartMode","Unattended","Retained",
                    "ThreadPerObject","MaxNumberOfThreads",
                    "AutoRefresh"):
                chk("vbp_field_value_format",
                    bool(re.fullmatch(r"-?\\d+",
                                      _km2.group(2).strip())),_ln)
    # v25-D: MAK/VBP meta 欄位格式''', 1),
    # FRM 層新檢查（frm_no_design_comment_lines 之後插入）
    ('''        chk("frm_no_design_comment_lines",not _design_comment,
            fname+" standalone comment in design section")''',
     '''        chk("frm_no_design_comment_lines",not _design_comment,
            fname+" standalone comment in design section")
        # v34-C: 設計屬性字母序（真 designer FRM 220/220 區塊；
        # BeginProperty 以 Font 為鍵）、FRX offset 單調遞增
        # （designer 循序寫入，稽核 732/732 檔）、設計段 Index
        # 整數、程式碼字串字面值閉合（每檔 1 項）
        _alpha_stack=[]; _frx_offs=[]
        for _ln in flines:
            _s=_ln.strip()
            if _s.startswith("BeginProperty"):
                _alpha_stack.append(None); continue  # Font 欄序非字母序
            if re.match(r"Begin\\s+\\S+\\s+\\S+\\s*$",_s):
                _alpha_stack.append([]); continue
            if _s in ("End","EndProperty"):
                if _alpha_stack:
                    _props=_alpha_stack.pop()
                    if _props is not None and len(_props)>=2:
                        chk("frm_design_props_alpha",
                            _props==sorted(_props,key=str.lower),
                            fname+" props not alpha "+str(_props[:6]))
                continue
            _pm2=re.match(r"([A-Za-z_]\\w*)\\s*=\\s*(.*)$",_s)
            if _pm2 and _alpha_stack and _alpha_stack[-1] is not None:
                _alpha_stack[-1].append(_pm2.group(1))
                if _pm2.group(1)=="Index":
                    chk("frm_index_integer",
                        bool(re.fullmatch(r"-?\\d+",
                             _pm2.group(2).split("'")[0].strip())),
                        fname+" Index="+_pm2.group(2)[:30])
            _fm2=re.search(r'\\.frx":([0-9A-Fa-f]+)',_s,re.I) or re.search(r"\\.FRX:([0-9A-Fa-f]+)",_s)
            if _fm2: _frx_offs.append(int(_fm2.group(1),16))
        if _frx_offs:
            chk("frx_offset_monotonic",_frx_offs==sorted(_frx_offs),
                fname+" frx offsets not monotonic")
        chk("code_string_literals_closed",
            _strings_closed(text),fname+" unclosed string literal")''', 1),
    # Font 欄序
    ('''            chk("frm_font_fields_complete",
                _fields>={"Name","Size","Charset","Weight","Underline","Italic","Strikethrough"},
                fname+" Font fields "+str(sorted(_fields)))''',
     '''            chk("frm_font_fields_complete",
                _fields>={"Name","Size","Charset","Weight","Underline","Italic","Strikethrough"},
                fname+" Font fields "+str(sorted(_fields)))
            # v34-C: Font 七欄 designer 序（fileformats 公開
            # 規格；稽核 1,148/1,148）
            chk("frm_font_field_order",
                re.findall(r"(?m)^\\s*(\\w+)\\s*=",_fm.group(1))==
                ["Name","Size","Charset","Weight","Underline",
                 "Italic","Strikethrough"],
                fname+" Font field order")''', 1),
    ('''        chk("bas_crlf",_lines_crlf(data),f+" not CRLF")''',
     '''        chk("bas_crlf",_lines_crlf(data),f+" not CRLF")
        chk("code_string_literals_closed",
            _strings_closed(text),f+" unclosed string literal")''', 1),
    ("            _fl=text.splitlines()",
     "            _fl=text.split(\"\\n\")  # v34-C: 0x85 非行界", 1),
    # helper
    ('''def check_project(out_dir):''',
     '''def _strings_closed(text):
    """每行 VB 字串字面值閉合（v34-C；行界僅 \\n）。"""
    for ln in text.split("\\n"):
        in_str=False; i=0
        while i<len(ln):
            c=ln[i]
            if in_str:
                if c=='"':
                    if ln[i+1:i+2]=='"': i+=2; continue
                    in_str=False
            elif c=='"': in_str=True
            elif c=="'": break
            i+=1
        if in_str: return False
    return True
def check_project(out_dir):''', 1),
]
for old, new, n in pairs:
    assert s.count(old) == n, (old[:60], s.count(old), n)
    s = s.replace(old, new)
open(p, "w", encoding="utf-8").write(s)
print("strict_checker_v34 patched", len(pairs))
