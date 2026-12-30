#!/usr/bin/env python3
"""strict_checker_v27 -> v28 擴項套用腳本。"""
import io, sys
path = sys.argv[1] if len(sys.argv) > 1 else "strict_checker_v28.py"
src = io.open(path, encoding="utf-8").read()

src = src.replace(
    '"""匯出專案嚴格結構檢查器（v27-C 擴項版，獨立於解碼器 parse_exported_project）。',
    '"""匯出專案嚴格結構檢查器（v28-C 擴項版，獨立於解碼器 parse_exported_project）。\n'
    'v28-C 擴項：FRM/BAS cp950 混合編碼回讀+重編碼一致、無 ???? 降級、\n'
    '行長 <=1023 byte、Menu 屬性集合/父層、BeginProperty 僅 Font\n'
    '（匯出器不變量）、FRM 程式碼段程序平衡、Declare 含 Lib、\n'
    '控制項名長度/保留字、尺寸非負、列舉屬性整數。依據：67 支\n'
    '語料稽核（audit_v28.py）+ 公開 VB 格式。IDE 實開未測。')

HELPERS = '''
def _decode_text(data):
    """cp950 混合編碼容錯回讀（同解碼器 _exp_decode_text 規格，
    獨立實作）：cp950 雙 byte 優先，餘高位 byte 以 latin1 保留。"""
    out=[]; i=0
    while i<len(data):
        b=data[i]
        if b<128:
            out.append(chr(b)); i+=1; continue
        if i+1<len(data):
            try:
                ch=data[i:i+2].decode("cp950")
                if ord(ch)>255:
                    out.append(ch); i+=2; continue
            except UnicodeDecodeError:
                pass
        out.append(chr(b)); i+=1
    return "".join(out)
def _encode_text(text):
    out=bytearray()
    for ch in text:
        o=ord(ch)
        if o<256: out.append(o)
        else:
            try: out+=ch.encode("cp950")
            except UnicodeEncodeError: out.append(0x3F)
    return bytes(out)
def _text_checks(chk,fname,data):
    text=_decode_text(data)
    chk("text_encoding_roundtrip",_encode_text(text)==data,
        fname+" encoding roundtrip")
    chk("text_no_qmark_run","????" not in re.sub(r'"[^"]*"',"",text),fname+" ???? run")
    chk("text_line_length",all(len(ln)<=1023 for ln in data.split(b"\\r\\n")),
        fname+" line >1023")
    return text
'''
anchor = "def check_project(out_dir):"
assert src.count(anchor) == 1
src = src.replace(anchor, HELPERS + anchor)

# FRM 解碼 + 編碼檢查
old = '''        data=open(path,"rb").read(); text=data.decode("latin1")
        chk("frm_crlf",_lines_crlf(data),fname+" not CRLF")'''
new = '''        data=open(path,"rb").read(); text=_text_checks(chk,fname,data)
        chk("frm_crlf",_lines_crlf(data),fname+" not CRLF")'''
assert src.count(old) == 1
src = src.replace(old, new)

# BAS 解碼 + 編碼檢查 + Declare Lib
old = '''        data=open(path,"rb").read(); text=data.decode("latin1")
        chk("bas_crlf",_lines_crlf(data),f+" not CRLF")'''
new = '''        data=open(path,"rb").read(); text=_text_checks(chk,f,data)
        chk("bas_crlf",_lines_crlf(data),f+" not CRLF")
        for _dm in re.finditer(r"(?mi)^\\s*Declare\\s+(?:Sub|Function)\\b.*$",text):
            chk("declare_has_lib",bool(re.search(r'(?i)\\bLib\\s+"',_dm.group(0))),
                f+" declare no Lib: "+_dm.group(0)[:60])'''
assert src.count(old) == 1
src = src.replace(old, new)

# 控制項名長度/保留字 + Menu 父層（Begin 處）
old = '''                chk("begin_name_ident",bool(IDENT.match(name)),f"{fname} bad name {name}")'''
new = '''                chk("begin_name_ident",bool(IDENT.match(name)),f"{fname} bad name {name}")
                chk("begin_name_length",len(name)<=40,f"{fname} name>40 {name}")
                chk("begin_name_not_reserved",name not in _RESERVED,
                    f"{fname} reserved name {name}")
                if cls.endswith("Menu") and depth>0 and stack:
                    chk("menu_parent",stack[-1][0].endswith(("Menu","Form")),
                        f"{fname} menu parent {stack[-1][0]}")'''
assert src.count(old) == 1
src = src.replace(old, new)

src = src.replace(
    'IDENT=re.compile(r\'^[A-Za-z_][A-Za-z0-9_]*$\')',
    'IDENT=re.compile(r\'^[A-Za-z_][A-Za-z0-9_]*$\')\n'
    '_RESERVED=set("Type Name Caption Text Value Index Count Left Top "\n'
    '    "Width Height Enabled Visible Tag Parent Object Sub Function End "\n'
    '    "If Then Else For Next While Do Loop Select Case Dim As String "\n'
    '    "Integer Long Boolean Variant Const Public Private Static "\n'
    '    "Declare Option Explicit Attribute Begin".split())\n'
    '_MENU_PROPS={"Caption","Index","HelpContextID","Checked","Enabled",\n'
    '    "Visible","Shortcut","NegotiatePosition","WindowList"}\n'
    '_ENUM_PROPS={"BorderStyle","Alignment","ScaleMode","Appearance",\n'
    '    "WindowState","StartUpPosition","MousePointer","DragMode",\n'
    '    "ScrollBars","Style","DrawMode","FillStyle","Shape","LinkMode",\n'
    '    "MultiSelect","Charset"}')

# Menu 屬性集合 + 尺寸非負 + 列舉整數（屬性行處，stack 已知）
old = '''                if val.startswith("&H"):'''
new = '''                if stack and stack[-1][0].endswith("Menu"):
                    chk("menu_prop_known",prop in _MENU_PROPS,
                        f"{fname} menu prop {prop}")
                _v0=val.split("'")[0].strip()
                if prop in ("Width","Height","ScaleWidth","ScaleHeight") \\
                        and re.fullmatch(r"-?[\\d.]+",_v0):
                    chk("size_nonnegative",float(_v0)>=0,
                        f"{fname} {prop}={_v0}")
                if prop in _ENUM_PROPS:
                    chk("enum_prop_integer",
                        bool(re.fullmatch(r"-?\\d+",_v0)),
                        f"{fname} {prop}={_v0[:30]}")
                if val.startswith("&H"):'''
assert src.count(old) == 1
src = src.replace(old, new)

# BeginProperty 僅 Font（匯出器不變量）
old = '''            if s.startswith("BeginProperty"):
                parts=s.split()'''
new = '''            if s.startswith("BeginProperty"):
                parts=s.split()
                chk("beginproperty_known",
                    len(parts)>1 and parts[1]=="Font",
                    f"{fname} BeginProperty {s[:40]}")'''
assert src.count(old) == 1
src = src.replace(old, new)

# FRM 程式碼段程序平衡 + Declare Lib（design_done 後以 regex 全文計，
# 設計段無 Sub/Declare 行，安全）
old = '''        _tabs=re.findall(r"(?m)^\\s*TabIndex\\s*=\\s*(-?\\d+)",text)'''
new = '''        _subs=len(re.findall(r"(?mi)^\\s*(?:Public\\s+|Private\\s+)?(?:Sub|Function)\\s+\\w+",text))
        _ends=len(re.findall(r"(?mi)^\\s*End\\s+(?:Sub|Function)\\s*$",text))
        chk("frm_code_proc_balance",_subs==_ends,
            f"{fname} proc {_subs} end {_ends}")
        for _dm in re.finditer(r"(?mi)^\\s*Declare\\s+(?:Sub|Function)\\b.*$",text):
            chk("declare_has_lib",bool(re.search(r'(?i)\\bLib\\s+"',_dm.group(0))),
                fname+" declare no Lib: "+_dm.group(0)[:60])
        _tabs=re.findall(r"(?m)^\\s*TabIndex\\s*=\\s*(-?\\d+)",text)'''
assert src.count(old) == 1
src = src.replace(old, new)

io.open(path, "w", encoding="utf-8").write(src)
print("strict patched", path)
