#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""匯出專案嚴格結構檢查器（v36-C 版，163 種：v36 擴項 BorderStyle 內建 0-1（Label/TextBox/PictureBox/Image 等公開值域；匯出稽核 3,705 例全 0/1）、LinkMode 0-3、CheckBox/OptionButton Value -1..2（VBX SSCheck/SSOption 255 不查）、Interval/MaxLength/DrawWidth/BorderWidth/Columns/HelpContextID 非負；修正保留字表過嚴（Text/Option 原版 VB2 控制項名+事件程序證據：WMORTPRO TextBox 陣列 Text(0-4)+Text_Change、KICKSTAR Menu Option，移除保留字判定，其餘屬性名保留待證據）與 dup_name_has_index 誤計根表單名（DISKERS Form Progress+Label Progress 原版值；根名只排除一筆，frm_dup_name_index_valid 同步修正全排除同名控制項之 bug）。TabIndex 容器語意假設（VBX 面板透明）試算否證：256 支舊口徑 21 檔/27 組、新口徑 23 檔/29 組，維持直接父層口徑。IDE 實開未測。
（v35-C 版，159 種：v35 擴項設計屬性 designer 對齊（真 designer FRM 62 檔 7,609 設計行 prop 補齊 16 欄+"=   "，逐行計）、內建類別列舉值域（VBX 自訂類別不查）、布林屬性擴列 KeyPreview/AutoRedraw/FontTransparent/MDIChild。IDE 實開未測。
（v34-C 版，157 種：v34 擴項設計屬性字母序（真 designer FRM 13 檔 220 區塊全字母序）、Font 七欄序、FRX offset 單調、程式碼字串字面值閉合、MAK meta 引號、VBP 設計器欄值格式、設計段 Index 整數；splitlines 改 split(\n) 修 0x85 假行界。IDE 實開未測。
（v33-C 版，150 種：v33 擴項設計段無獨立註解行（搬移至程式碼段）、FRX offset 至少4 位 hex、顏色 &H8位&、VBP Type 首行、MAK meta 尾段連續五欄、Attribute 值格式、Object GUID 大寫；依據 193 支稽核（顏色 12,146/12,146、FRX offset 3,081/3,081、VBP Type 首行 64/64、MAK 尾段 129/129、Attribute 1,800/1,800）+ fileformats.org 公開規格。IDE 實開未測。
（v32-C 版，143 種：v32 擴項縮排
3*depth、字串型屬性引號、數值型屬性整數、Font 旗標/大小、
ShadowColor、Scale 幾何；依據 172 支稽核。IDE 實開未測。
（v31-C 版，獨立於解碼器 parse_exported_project）。
v31-C 擴項（127->137 種）：VERSION 首行、Object 在 Begin 前、
幾何屬性數值、顏色屬性格式+符號常數須有 Const 定義（BONDS
BKGNDGRAY 證據）、Font Name 引號/Charset 數值、程序名同檔唯一、
Declare Lib 名格式、專案清單表單在模組前。依據：151 支 v30
匯出稽核（幾何 38,732/38,732、顏色 13,069 數值/&H + 3 符號
常數皆有定義、Font 872/872、Object/VERSION 1,035/1,035、
程序名 1,035/1,035、表單在模組前 151/151）。IDE 實開未測。
v30-C：TabIndex 唯一改同容器範圍（VB tab order 以容器為單位；
BLINC CardFile 跨容器重複為原版合法、舊全表單口徑誤判）、
MAK VBX 前綴重複行檢查（W3DLABEL+3DLABEL 型掃描假影）、
MAK meta 尾段順序（ProjWinSize/ProjWinShow/IconForm，PRONOM
MAK 簽名尾段對照）。IDE 實開未測。
v29-C 擴項：MAK 目標 8.3 檔名（專案/表單/BAS/FRX/VBX，VB3/Win3.1
FAT 依據；v28 稽核 33/45 MAK 專案含非 8.3 檔名）、文字檔尾 CRLF、
VB6 FRM Object 行格式（Object = "{GUID}#x.y#0"; "FILE.OCX"）、
BAS Attribute 已知集合、Type/Enum 宣告平衡、Declare Alias 引號、
FRX offset hex 大寫、VBP/MAK 清單檔名大小寫與目錄一致、
FRM Attribute 在程序之前。IDE 實開未測。
v28-C 擴項：FRM/BAS cp950 混合編碼回讀+重編碼一致、無 ???? 降級、
行長 <=1023 byte、Menu 屬性集合/父層、BeginProperty 僅 Font
（匯出器不變量）、FRM 程式碼段程序平衡、Declare 含 Lib、
控制項名長度/保留字、尺寸非負、列舉屬性整數。依據：67 支
語料稽核（audit_v28.py）+ 公開 VB 格式。IDE 實開未測。
v27-C 擴項：Shortcut 文字 token（非數值）、VB6 BAS 首行
Attribute、VBP 設計器欄位齊全+meta 引號、FRX $ 字串前綴、
FRX 無孤兒、FRM Object ⊆ VBP Object、TabIndex/Index 非負、
Font Weight/Size 值域、Attribute 五欄順序、根類別目標一致、
同名控制項 Index 全有/唯一/同類別、StdPicture CLSID 更正
（v26 _frx_record_len 誤用 0435e30b…e3d9，正確小端序
0452e30b918fce119de300aa004bb851；圖片記錄非 lt 者必須
帶正確 CLSID，錯誤 CLSID 不再被 caption-string 路徑掩蓋）。
依據: 公開 FRM/VBP/BAS 格式範例（fileformats.org、vb6parse
ShortCut、twinBASIC MenuAccelConstants、VB6 FRX $ 字串參照
範例）+ 語料真 MAK/FRM。
v25-D 擴項：同區塊重複設計屬性、控制字元、Font StdFont GUID 規則
（自訂類別帶 GUID/內建不帶）、MAK/VBP meta 欄位格式、&H 色碼格式。
依據: 語料真專案 SCROLL-1.* / ATT.*（VERSION 2.00 FRM、MAK CRLF+VBX 全路徑、
FRX u32 長度記錄、參照不加引號 hex offset）+ VB6 FRM/VBP 公開格式
（VERSION 5.00、Attribute VB_Name、Object/Reference、FRX 引號參照）。
v26-D 擴項：TabIndex 唯一、Font 七欄齊全、布林屬性 -1/0、
Attribute 已知集合、根表單名唯一、Startup/IconForm 目標存在
（Startup 可為 Sub Main）、FRX 圖片 payload 魔數（BMP/ICO/
GIF/WMF/JPEG，含 StdPicture CLSID 後 payload）。
依據: fileformats.org VB6 forms/projects 公開格式說明 +
46 專案語料調查（316 表單 TabIndex 無重複、Font 155 區塊
七欄齊全、布林值僅 -1/0）。
IDE 實開未測：本檢查器僅格式層級，不宣稱 IDE 可開。"""
import os, re, struct
IDENT=re.compile(r'^[A-Za-z_][A-Za-z0-9_]*$')
# Index/Text/Option 除外: 原版控制項名證據 (BLINC Menu Index、
# WMORTPRO TextBox 陣列 Text+Text_Change、KICKSTAR Menu Option;
# v36-C 256 支匯出普查保留字名命中僅此三詞)。其餘屬性名
# (Name/Caption/Value/...) 無原版證據, 保守保留待證據。
_RESERVED=set("Type Name Caption Value Count Left Top "
    "Width Height Enabled Visible Tag Parent Object Sub Function End "
    "If Then Else For Next While Do Loop Select Case Dim As String "
    "Integer Long Boolean Variant Const Public Private Static "
    "Declare Explicit Attribute Begin".split())
_MENU_PROPS={"Caption","Index","HelpContextID","Checked","Enabled",
    "Visible","Shortcut","NegotiatePosition","WindowList"}
_ENUM_PROPS={"BorderStyle","Alignment","ScaleMode","Appearance",
    "WindowState","StartUpPosition","MousePointer","DragMode",
    "ScrollBars","Style","DrawMode","FillStyle","Shape","LinkMode",
    "MultiSelect","Charset"}
def _lines_crlf(data):
    if not data: return True
    return data.count(b"\n")==data.count(b"\r\n")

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
    chk("text_line_length",all(len(ln)<=1023 for ln in data.split(b"\r\n")),
        fname+" line >1023")
    chk("text_final_crlf",data.endswith(b"\r\n") or not data,
        fname+" no final CRLF")
    return text
def _strings_closed(text):
    """每行 VB 字串字面值閉合（v34-C；行界僅 \n）。"""
    for ln in text.split("\n"):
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
def check_project(out_dir):
    """回 dict checks{name:{ok,total}}, errors[], consistency。"""
    checks={}; errors=[]
    def chk(name,ok,err=None):
        c=checks.setdefault(name,{"ok":0,"total":0}); c["total"]+=1
        if ok: c["ok"]+=1
        elif err and len(errors)<40: errors.append(err)
        return ok
    files=sorted(os.listdir(out_dir))
    proj=[f for f in files if f.lower().endswith((".mak",".vbp"))]
    chk("project_file_single",len(proj)==1,f"proj={proj}")
    if not proj: return {"checks":checks,"errors":errors,"consistency":0.0}
    pf=proj[0]; is_vbp=pf.lower().endswith(".vbp")
    raw=open(os.path.join(out_dir,pf),"rb").read()
    chk("project_crlf",_lines_crlf(raw),f"{pf} not CRLF")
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
            pf+" tail "+str(_plines[-5:]))
    lines=[ln.strip() for ln in raw.decode("latin1").splitlines() if ln.strip()]
    form_files=[]; bas_files=[]; vbx=[]; meta={}
    vbp_object_guids=[]; bas_module_names={}; frm_object_guids=[]
    referenced_frx=set()
    for ln in lines:
        if is_vbp:
            m=re.match(r"(Form|MDIForm)=(.+)$",ln)
            if m: form_files.append(m.group(2).strip()); continue
            m=re.match(r"Module=([^;]+);\s*(.+)$",ln)
            if m:
                bas_files.append(m.group(2).strip())
                bas_module_names[m.group(2).strip()]=m.group(1).strip()
                continue
            if ln.startswith("Object="):
                chk("vbp_object_format",bool(re.match(
                    r'Object=\{[0-9A-Fa-f-]{36}\}#\d+\.\d+#\d+;\s*\S+\.OCX$',ln,re.I)),ln)
                _gm=re.search(r"\{([0-9A-Fa-f-]{36})\}",ln)
                if _gm: vbp_object_guids.append(_gm.group(1).upper())
                continue
            if ln.startswith("[") and ln.endswith("]"):
                chk("vbp_section_known",ln=="[MS Transaction Server]",ln); continue
            if ln.startswith("Reference="):
                chk("vbp_reference_format",bool(re.match(
                    r"Reference=\*\\G\{[0-9A-Fa-f-]{36}\}#\d+\.\d+#\d+#.+#.+",ln)),ln); continue
            m=re.match(r"([\w()]+)=(.*)$",ln)
            if m: meta[m.group(1)]=m.group(2).strip().strip('"')
            else: chk("vbp_line_known",False,"unknown VBP line: "+ln)
        else:
            m=re.match(r"(\w+)=\"?([^\"]*)\"?$",ln)
            if m and m.group(1) in ("ProjWinSize","ProjWinShow","IconForm","Title","ExeName","HelpFile","Name"):
                meta[m.group(1)]=m.group(2)
            elif re.search(r"\.FRM$",ln,re.I): form_files.append(ln)
            elif re.search(r"\.BAS$",ln,re.I): bas_files.append(ln)
            elif re.search(r"\.(VBX|DLL)$",ln,re.I):
                # v26-D: STATUS.DLL 型控制項庫行同 .VBX 看待
                vbx.append(ln)
                chk("mak_vbx_line_format",bool(re.fullmatch(r"[\w .\\:-]+\.(VBX|DLL)",ln,re.I)),ln)
            else: chk("mak_line_known",False,"unknown MAK line: "+ln)
    chk("project_forms_nonempty",len(form_files+bas_files)>0)  # v33-C 無表單模組型專案合法 (PLAYNOW)
    chk("project_no_dup_files",len(form_files+bas_files)==len(set(x.lower() for x in form_files+bas_files)),
        "dup project files")
    chk("mak_vbx_unique",len(vbx)==len(set(x.lower() for x in vbx)),"dup VBX lines")
    # v30-C: VBX 行不得為另一 VBX 行的 1 字前綴版（清單掃描假影）
    _vbx_base=[os.path.basename(x).upper() for x in vbx]
    chk("mak_vbx_no_prefix_dup",
        not any(a[1:]==b for a in _vbx_base for b in _vbx_base if a!=b),
        "VBX prefix dup "+str(_vbx_base))
    if not is_vbp:
        # v30-C: MAK meta 尾段順序 ProjWinSize<ProjWinShow<IconForm
        _meta_pos={k:next((i for i,ln in enumerate(lines)
                           if ln.startswith(k+"=")),None)
                   for k in ("ProjWinSize","ProjWinShow","IconForm")}
        _seq=[_meta_pos[k] for k in ("ProjWinSize","ProjWinShow","IconForm")
              if _meta_pos[k] is not None]
        chk("mak_meta_order",_seq==sorted(_seq),
            "MAK meta order "+str(_meta_pos))
    for f in form_files+bas_files:
        chk("project_files_exist",os.path.isfile(os.path.join(out_dir,f)),"missing "+f)
        chk("project_filename_case_exact",f in files,
            "case mismatch "+f)
    if not is_vbp:
        def _is83(fn):
            stem,dot,ext=fn.rpartition(".")
            return bool(dot) and 1<=len(stem)<=8 and 1<=len(ext)<=3 \
                and " " not in fn
        chk("mak_project_filename_83",_is83(pf),pf)
        for f in form_files+bas_files+vbx:
            chk("mak_filename_83",_is83(os.path.basename(f)),f)
        for f in files:
            if f.lower().endswith(".frx"):
                chk("mak_filename_83",_is83(f),f)
    # 孤兒: 目錄內 FRM/BAS 必須被專案清單引用
    # v31-C: 專案清單表單在模組前（151/151 稽核）
    _kinds=[]
    for _ln in lines:
        if re.search(r"\.FRM$",_ln,re.I) or _ln.startswith(("Form=","MDIForm=")): _kinds.append("F")
        elif re.search(r"\.BAS$",_ln,re.I) or _ln.startswith("Module="): _kinds.append("B")
    chk("project_forms_before_modules",
        "B" not in _kinds or "F" not in _kinds
        or max(i for i,k in enumerate(_kinds) if k=="F")
           < min(i for i,k in enumerate(_kinds) if k=="B"),
        "modules before forms "+str(_kinds))
    # v31-C: 符號顏色常數定義預掃（Const 名集合，跨 FRM/BAS）
    _const_names=set()
    for _f in files:
        if _f.lower().endswith((".frm",".bas")):
            _t=_decode_text(open(os.path.join(out_dir,_f),"rb").read())
            _const_names.update(x.upper() for x in re.findall(
                r"(?mi)^\s*(?:Public\s+|Private\s+)?Const\s+(\w+)",_t))
    listed={x.lower() for x in form_files+bas_files}
    for f in files:
        if f.lower().endswith((".frm",".bas")):
            chk("no_orphan_frm_bas",f.lower() in listed,"orphan "+f)
    if is_vbp:
        for k in ("Type","Name","Startup","Title","ExeName32") + (("IconForm",) if form_files else ()):  # v33-C
            chk("vbp_meta_"+k,k in meta,f"VBP missing {k}")
        for k in ("HelpFile","Command32","HelpContextID","CompatibleMode",
                  "MajorVer","MinorVer","RevisionVer","AutoIncrementVer",
                  "ServerSupportFiles","CompilationType","OptimizationType",
                  "FavorPentiumPro(tm)","CodeViewDebugInfo","NoAliasing",
                  "BoundsCheck","OverflowCheck","FlPointCheck","FDIVCheck",
                  "UnroundedFP","StartMode","Unattended","Retained",
                  "ThreadPerObject","MaxNumberOfThreads","AutoRefresh"):
            chk("vbp_designer_field_"+k,k in meta,f"VBP missing {k}")
    else:
        for k in ("ProjWinSize","ProjWinShow","Title","ExeName"):  # IconForm 真檔可缺 (SCROLL-1)
            chk("mak_meta_"+k,k in meta,f"MAK missing {k}")
    _quoted=("IconForm","Startup","HelpFile","Title","ExeName32","Command32",
             "Name","HelpContextID","CompatibleMode") if is_vbp else \
            ("IconForm","Title","ExeName")
    for _ln in lines:
        _km=re.match(r"([\w()]+)=(.*)$",_ln)
        if _km and _km.group(1) in _quoted:
            chk("project_meta_quoting",
                bool(re.fullmatch(r'"[^"]*"',_km.group(2).strip())),_ln)
        elif _km and _km.group(1) in ("ProjWinSize","ProjWinShow","MajorVer",
                                      "MinorVer","RevisionVer","AutoIncrementVer"):
            chk("project_meta_quoting",not _km.group(2).strip().startswith('"'),_ln)
    # v34-C: MAK Title/ExeName/IconForm 引號（真 MAK 10 檔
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
            _km2=re.match(r"([\w()]+)=(.*)$",_ln)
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
                    bool(re.fullmatch(r"-?\d+",
                                      _km2.group(2).strip())),_ln)
    # v25-D: MAK/VBP meta 欄位格式
    if is_vbp:
        if "Type" in meta: chk("vbp_type_format",meta["Type"] in ("Exe","OleDll","Control","OleExe"),meta["Type"])
        if "Name" in meta: chk("vbp_name_identifier",bool(re.fullmatch(r"[A-Za-z_]\w{0,39}",meta["Name"])),meta["Name"])
        if "ExeName32" in meta: chk("vbp_exename32_format",meta["ExeName32"].upper().endswith((".EXE",".SCR")),meta["ExeName32"])
        for k in ("MajorVer","MinorVer","RevisionVer","HelpContextID","CompatibleMode"):
            if k in meta: chk("vbp_numeric_field",bool(re.fullmatch(r"-?\d+",meta[k])),k+"="+meta[k])
    else:
        if "ProjWinSize" in meta: chk("mak_projwinsize_format",bool(re.fullmatch(r"-?\d+,-?\d+,-?\d+,-?\d+",meta["ProjWinSize"])),meta["ProjWinSize"])
        if "ProjWinShow" in meta: chk("mak_projwinshow_format",meta["ProjWinShow"].isdigit(),meta["ProjWinShow"])
        if "ExeName" in meta: chk("mak_exename_format",meta["ExeName"].upper().endswith((".EXE",".SCR")),meta["ExeName"])
    roots=[]; _all_ctrl_names=set()  # v38-C 專案層名稱唯一
    for fname in form_files:
        path=os.path.join(out_dir,fname)
        if not os.path.isfile(path): continue
        data=open(path,"rb").read(); text=_text_checks(chk,fname,data)
        chk("frm_crlf",_lines_crlf(data),fname+" not CRLF")
        chk("frm_no_control_chars",not any(b<32 and b not in (9,10,13) for b in data),fname+" control chars")
        flines=text.split("\n")  # v34-C: 0x85 非行界
        vm=re.match(r"VERSION (\d+\.\d+)",flines[0]) if flines else None
        chk("frm_version_line",vm is not None,fname+" no VERSION")
        chk("frm_version_first_line",
            bool(flines) and flines[0].strip().startswith("VERSION "),
            fname+" VERSION not first line")
        _fb=next((i for i,l in enumerate(flines)
                  if l.strip().startswith("Begin ")),len(flines))
        chk("frm_object_before_begin",
            all(i<_fb for i,l in enumerate(flines)
                if l.strip().startswith("Object =")),
            fname+" Object after Begin")
        if vm:
            want="5.00" if is_vbp else None
            if want: chk("frm_version_target",vm.group(1)==want,f"{fname} VERSION {vm.group(1)}")
            else: chk("frm_version_target",vm.group(1) in ("1.00","2.00"),f"{fname} VERSION {vm.group(1)}")
        # Object 標頭 (VB6) 必須在 VERSION 後、Begin 前
        depth=0; root=None; names={}; frx_spans={}; design_done=False
        _seen_index=set()  # v37-C frm_index_unique
        stack=[]  # [class, set(props), name, Index值] v27-C 節點追蹤
        nodes=[]  # (name_lower, class, Index值)
        for ln in flines:
            s=ln.strip()
            if design_done:
                if s.startswith("Attribute "):
                    m=re.match(r'Attribute VB_Name = "([^"]+)"',s)
                    if m and root: chk("frm_attribute_name",m.group(1)==root[1],
                                       f"{fname} VB_Name {m.group(1)} != {root[1]}")
                continue
            m=re.match(r"Begin\s+(\S+)\s+(\S+)\s*$",s)
            if m:
                cls,name=m.group(1),m.group(2)
                chk("frm_indent_depth",
                    len(ln)-len(ln.lstrip(" "))==3*depth,
                    f"{fname} Begin indent depth={depth}")
                chk("begin_class_ident",bool(re.fullmatch(r"[A-Za-z_][\w.]*",cls)) and ":" not in cls,
                    f"{fname} bad class {cls}")
                chk("begin_name_ident",bool(IDENT.match(name)),f"{fname} bad name {name}")
                chk("begin_name_length",len(name)<=40,f"{fname} name>40 {name}")
                chk("begin_name_not_reserved",name not in _RESERVED,
                    f"{fname} reserved name {name}")
                if cls in ("Menu","VB.Menu") and depth>0 and stack:
                    chk("menu_parent",stack[-1][0].endswith(("Menu","Form")),
                        f"{fname} menu parent {stack[-1][0]}")
                if depth==0: root=(cls,name)
                names.setdefault(name.lower(),[]).append(cls)
                stack.append([cls,set(),name,None,{}])
                depth+=1; continue
            if s=="End":
                depth-=1; chk("frm_end_balance",depth>=0,fname+" End underflow")
                if stack:
                    _n=stack.pop(); nodes.append((_n[2].lower(),_n[0],_n[3]))
                    if _n[0].rsplit(".",1)[-1] in ("HScrollBar","VScrollBar"):
                        def _sg(k,dv,_p=_n[4]):
                            _v=_p.get(k,"").split("'")[0].strip()
                            return int(_v) if re.fullmatch(r"-?\d+",_v) else dv
                        _mn,_mx,_vv=_sg("Min",0),_sg("Max",32767),_sg("Value",0)
                        chk("frm_scrollbar_value_in_range",
                            min(_mn,_mx)<=_vv<=max(_mn,_mx),
                            f"{fname} {_n[0]} {_n[2]} Min={_mn} Max={_mx} Value={_vv}")
                if depth==0 and root: design_done=True
                continue
            if s.startswith("BeginProperty"):
                parts=s.split()
                chk("beginproperty_known",
                    len(parts)>1 and parts[1]=="Font",
                    f"{fname} BeginProperty {s[:40]}")
                if len(parts)>1 and parts[1]=="Font" and stack:
                    parent=stack[-1][0]
                    builtin=parent.startswith("VB.") or parent in ("Form","MDIForm","PictureBox","Label","Frame","CheckBox","OptionButton","ComboBox","ListBox","TextBox","CommandButton","Timer","DriveListBox","DirListBox","FileListBox","Shape","Line","Image","Data","OLE","Menu")
                    has_guid="{0BE35203-8F91-11CE-9DE3-00AA004BB851}" in s.upper()
                    chk("frm_font_guid_rule",has_guid!=builtin,f"{fname} Font GUID parent={parent} has={has_guid}")
                stack.append(["BeginProperty",set(),parts[1] if len(parts)>1 else "",None,{}])
                depth+=1; continue
            if s=="EndProperty":
                depth-=1
                if stack: stack.pop()
                continue
            if s.startswith("Attribute "):
                m=re.match(r'Attribute VB_Name = "([^"]+)"',s)
                if m and root: chk("frm_attribute_name",m.group(1)==root[1],
                                   f"{fname} VB_Name {m.group(1)} != {root[1]}")
                continue
            if s.startswith("'") or s.startswith("VERSION") or s.startswith("Object ="):
                continue
            # 屬性行: Name = value  (值可含註解 '...)
            m=re.match(r"^([A-Za-z_]\w*)\s*=\s*(.+)$",s)
            if m:
                prop,val=m.group(1),m.group(2).strip()
                chk("prop_name_ident",not prop.startswith("prop_"),f"{fname} leaked {prop}")
                if stack:
                    chk("frm_no_duplicate_props",prop not in stack[-1][1],f"{fname} dup {stack[-1][0]}.{prop}")
                    stack[-1][1].add(prop); stack[-1][4][prop]=val
                    if prop=="Index": stack[-1][3]=val.split("'")[0].strip()
                if stack and stack[-1][0] in ("Menu","VB.Menu"):  # SSMenu 等 VBX 自訂選單幾何屬性合法 (BONDS 證據)
                    chk("menu_prop_known",prop in _MENU_PROPS,
                        f"{fname} menu prop {prop}")
                _v0=val.split("'")[0].strip()
                if prop in ("Width","Height","ScaleWidth","ScaleHeight") \
                        and re.fullmatch(r"-?[\d.]+",_v0):
                    chk("size_nonnegative",float(_v0)>=0,
                        f"{fname} {prop}={_v0}")
                if prop in _ENUM_PROPS:
                    chk("enum_prop_integer",
                        bool(re.fullmatch(r"-?\d+",_v0)),
                        f"{fname} {prop}={_v0[:30]}")
                # v35-C: 設計屬性 designer 對齊（逐行；prop<=16
                # 補齊 16 欄 + "=   "；>16 真檔無例不查）
                _am=re.match(r"^(\s*)([A-Za-z_]\w*)(\s*)=(\s*)",ln.rstrip("\r"))
                if _am and len(prop)<=16:
                    chk("frm_design_prop_alignment",
                        len(_am.group(2))+len(_am.group(3))==16
                        and _am.group(4)=="   ",
                        f"{fname} {prop} alignment")
                # v35-C: 內建類別列舉值域（公開 VB 屬性值域；
                # VBX 自訂類別如 SSPanel Alignment 0-8、Gauge
                # Style 3 不查；Shape/Line BorderStyle 0-6）
                _cls=stack[-1][0] if stack else ""
                _builtin=_cls.startswith("VB.") or _cls in ("Form","MDIForm","PictureBox","Label","Frame","CheckBox","OptionButton","ComboBox","ListBox","TextBox","CommandButton","Timer","DriveListBox","DirListBox","FileListBox","Shape","Line","Image","Data","OLE","Menu","HScrollBar","VScrollBar")
                _rng=None
                if _builtin:
                    if prop=="BorderStyle":
                        _rng=(0,6) if _cls in ("Shape","VB.Shape","Line","VB.Line") else (0,5) if _cls in ("Form","VB.Form","MDIForm","VB.MDIForm") else None
                    elif prop=="Alignment" and _cls in ("Label","VB.Label","TextBox","VB.TextBox","CheckBox","VB.CheckBox","OptionButton","VB.OptionButton"):
                        _rng=(0,2)
                    elif prop=="Style" and _cls in ("ComboBox","VB.ComboBox"):
                        _rng=(0,2)
                    elif prop=="Style" and _cls in ("ListBox","VB.ListBox"):
                        _rng=(0,1)
                    else:
                        _rng={"ScaleMode":(0,7),"WindowState":(0,2),
                          "StartUpPosition":(0,3),"DrawMode":(1,16),
                          "DrawStyle":(0,6),"FillStyle":(0,7),
                          "Shape":(0,5),"ScrollBars":(0,3),
                          "DragMode":(0,1),"BackStyle":(0,1),
                          "Appearance":(0,1),"MultiSelect":(0,2),
                          "MousePointer":(0,15)}.get(prop)
                if _rng and re.fullmatch(r"-?\d+",_v0):
                    chk("frm_enum_value_range",
                        _rng[0]<=int(_v0)<=_rng[1],
                        f"{fname} {_cls}.{prop}={_v0}")
                # v36-C: 逐欄值域對照公開規格 (內建類別限定,
                # VBX 自訂類別不查: SSCheck/SSOption Value 255、
                # SSPanel BorderWidth 0 等原版值不誤抓)
                if _builtin and re.fullmatch(r"-?\d+",_v0):
                    _iv=int(_v0)
                    if prop=="BorderStyle" and _cls.rsplit(".",1)[-1] in (
                            "Label","TextBox","PictureBox","Image",
                            "Frame","ListBox","ComboBox","DirListBox",
                            "DriveListBox","FileListBox","Data","OLE"):
                        chk("frm_borderstyle_range",_iv in (0,1),
                            f"{fname} {_cls}.BorderStyle={_v0}")
                    if prop=="LinkMode":
                        chk("frm_linkmode_range",0<=_iv<=3,
                            f"{fname} {_cls}.LinkMode={_v0}")
                    if prop=="Value" and _cls.rsplit(".",1)[-1] in (
                            "CheckBox","OptionButton"):
                        chk("frm_value_range",-1<=_iv<=2,
                            f"{fname} {_cls}.Value={_v0}")
                    if prop in ("Interval","MaxLength","DrawWidth",
                                "BorderWidth","Columns","HelpContextID"):
                        chk("frm_nonnegative_prop",_iv>=0,
                            f"{fname} {_cls}.{prop}={_v0}")
                    # v37-C: 逐欄值域擴項 (公開規格+277支稽核
                    # audit_fields_v37: TabIndex 22,708/Index
                    # 9,054 全非負、Interval max 65,000、
                    # MaxLength max 4,096; 新檢查分母增加,
                    # 非匯出品質提升, 分開揭露)
                    if prop=="Interval":
                        chk("frm_interval_max",_iv<=65535,
                            f"{fname} {_cls}.Interval={_v0}")
                    if prop=="MaxLength" and _cls.rsplit(".",1)[-1]=="TextBox":
                        chk("frm_maxlength_max",_iv<=65535,
                            f"{fname} {_cls}.MaxLength={_v0}")
                    # v38-C: 值域擴項 (313支稽核 audit_fields_v38:
                    # Charset 全0、Small/LargeChange 2..5000、
                    # 捲軸 Min/Max/Value -5000..30000、DrawWidth
                    # 2..100、BorderWidth 2..11; 公開規格對照)
                    if _cls.rsplit(".",1)[-1] in ("HScrollBar","VScrollBar"):
                        if prop in ("SmallChange","LargeChange"):
                            chk("frm_scrollbar_change_range",
                                1<=_iv<=32767,
                                f"{fname} {_cls}.{prop}={_v0}")
                        if prop in ("Min","Max","Value"):
                            chk("frm_scrollbar_minmax_int16",
                                -32768<=_iv<=32767,
                                f"{fname} {_cls}.{prop}={_v0}")
                    if prop=="DrawWidth":
                        chk("frm_drawwidth_range",1<=_iv<=32767,
                            f"{fname} {_cls}.DrawWidth={_v0}")
                    if prop=="BorderWidth":
                        chk("frm_borderwidth_range",1<=_iv<=32767,
                            f"{fname} {_cls}.BorderWidth={_v0}")
                # v37-C: TabIndex/Index 全類別 (含 VBX) 非負/唯一
                if re.fullmatch(r"-?\d+",_v0) and prop in ("TabIndex","Index"):
                    _iv2=int(_v0)
                    if prop=="TabIndex":
                        chk("frm_tabindex_nonneg",_iv2>=0,
                            f"{fname} {_cls}.TabIndex={_v0}")
                        chk("frm_tabindex_max",_iv2<=32767,
                            f"{fname} {_cls}.TabIndex={_v0}")
                    else:
                        chk("frm_index_nonneg",_iv2>=0,
                            f"{fname} {_cls}.Index={_v0}")
                        chk("frm_index_max",_iv2<=32767,
                            f"{fname} {_cls}.Index={_v0}")
                        _ik=(stack[-1][2].lower(),_iv2) if stack else None
                        chk("frm_index_unique",_ik not in _seen_index,
                            f"{fname} dup {_cls} Index={_v0}")
                        if _ik: _seen_index.add(_ik)
                if prop in ("Left","Top","ClientLeft","ClientTop",
                            "ClientWidth","ClientHeight"):
                    chk("geom_prop_numeric",
                        bool(re.fullmatch(r"-?\d+(\.\d+)?",_v0)),
                        f"{fname} {prop}={_v0[:30]}")
                chk("frm_indent_depth",
                    len(ln)-len(ln.lstrip(" "))==3*len(stack),
                    f"{fname} prop indent {prop}")
                if prop in ("Caption","Text","Tag","LinkTopic",
                            "FontName"):
                    chk("string_prop_quoted",
                        bool(re.match(r'^"(?:[^"]|"")*"\s*(\'.*)?$',
                                      val))
                        or ".frx" in val.lower(),
                        f"{fname} {prop}={val[:40]}")
                if prop in ("Interval","MaxLength","HelpContextID",
                            "BackStyle","X1","X2","Y1","Y2","Min",
                            "Max","Value","SmallChange",
                            "LargeChange") and not (
                        prop=="Value" and stack and
                        stack[-1][0]=="Init"):  # v33-C Init.Value 為字串
                    chk("numeric_prop_integer",
                        bool(re.fullmatch(r"-?\d+",_v0)),
                        f"{fname} {prop}={_v0[:30]}")
                if prop in ("FontBold","FontItalic","FontStrikethru",
                            "FontUnderline"):
                    chk("font_flag_boolean",_v0 in ("-1","0"),
                        f"{fname} {prop}={_v0[:20]}")
                if prop=="FontSize":
                    chk("font_size_numeric",
                        bool(re.fullmatch(r"\d+(\.\d+)?",_v0))
                        and float(_v0)>0,
                        f"{fname} FontSize={_v0[:20]}")
                if prop in ("ScaleLeft","ScaleTop","ScaleWidth",
                            "ScaleHeight"):
                    chk("scale_geom_numeric",
                        bool(re.fullmatch(r"-?\d+(\.\d+)?",_v0)),
                        f"{fname} {prop}={_v0[:30]}")
                if prop in ("BackColor","ForeColor","FillColor",
                            "BorderColor","ShadowColor"):
                    _is_const=bool(re.fullmatch(r"[A-Za-z_]\w*",_v0))
                    chk("color_prop_format",
                        bool(re.fullmatch(r"&H[0-9A-Fa-f]+&?|-?\d+",_v0))
                        or _is_const,
                        f"{fname} {prop}={_v0[:30]}")
                    if _v0.startswith("&H"):
                        # v33-C: 顏色 &H00FFFFFF& 形式（fileformats
                        # 公開規格；12,146/12,146 稽核）
                        chk("color_hex_8digit_ampersand",
                            bool(re.fullmatch(r"&H[0-9A-F]{8}&",_v0)),
                            f"{fname} {prop}={_v0[:30]}")
                    if _is_const:
                        chk("frm_color_const_defined",
                            _v0.upper() in _const_names,
                            f"{fname} {prop}={_v0} no Const")
                if val.startswith("&H"):
                    chk("frm_hex_value_format",bool(re.fullmatch(r"&H[0-9A-Fa-f]+&?(\s*'.*)?",val)),f"{fname} {prop}={val[:40]}")
                # FRX 參照
                fm=re.fullmatch(r'(\$)?(?:"([^"]+\.frx)":([0-9A-Fa-f]+)|(\S+\.FRX):([0-9A-Fa-f]+))(\s+\'.*)?',val,re.I)
                if fm:
                    quoted=fm.group(2) is not None
                    chk("frx_ref_quoting",quoted==is_vbp,f"{fname} {prop} quoting")
                    _is_str=not (re.search(r"Picture|Icon|Bitmap|^Pic",prop)
                                 or prop in ("Text","List","ItemData"))
                    chk("frx_string_dollar_prefix",
                        (fm.group(1) is not None)==(is_vbp and _is_str),
                        f"{fname} {prop} $ prefix")
                    frx_name=fm.group(2) or fm.group(4); off=int(fm.group(3) or fm.group(5),16)
                    referenced_frx.add(frx_name.lower())
                    fpath=os.path.join(out_dir,frx_name)
                    if not os.path.isfile(fpath):
                        ci=[x for x in files if x.lower()==frx_name.lower()]
                        if ci: fpath=os.path.join(out_dir,ci[0])
                    chk("frx_name_case_exact",os.path.basename(fpath)==frx_name,
                        f"{fname} frx case {frx_name} vs {os.path.basename(fpath)}")
                    if chk("frx_file_exist",os.path.isfile(fpath),f"{fname} missing {frx_name}"):
                        fdata=open(fpath,"rb").read()
                        rec=_frx_record_len(fdata,off,is_vbp,prop)
                        if chk("frx_record_parse",rec is not None,
                               f"{fname} {prop} @{off:04X} unparseable"):
                            frx_spans.setdefault(frx_name,[]).append((off,off+rec,prop))
                            if re.search(r"Picture|Icon|Bitmap|^Pic",prop):
                                chk("frx_picture_magic",
                                    _picture_magic(fdata[off:off+rec],is_vbp),
                                    f"{fname} {prop} @{off:04X} bad magic")
                    continue
                # 字串值引號平衡 (VB 雙引號跳脫 "")
                if val.startswith('"'):
                    # VB 字串: "" 為跳脫引號; 其後可接 ' 註解
                    chk("frm_string_quotes",
                        bool(re.match(r'^"(?:[^"]|"")*"\s*(\'.*)?$',val)),
                        f"{fname} {prop}={val[:60]}")
                continue
            if s and depth>0:
                chk("frm_line_known",False,f"{fname} unknown line: {s[:70]}")
        # v37-C: 行長上限 1024 (稽核 max 994) 與單表單控制項
        # 名上限 254 (稽核 max 154); 每表單各計 1 項避免灌分母
        chk("frm_line_length",
            all(len(x.rstrip("\r"))<=1024 for x in flines),
            fname+" line>1024")
        _all_ctrl_names.update(names)
        chk("frm_control_name_count",len(names)<=254,
            f"{fname} control names {len(names)}>254")
        chk("frm_blocks_closed",depth==0,f"{fname} depth={depth}")
        chk("frm_root_present",root is not None,fname+" no root")
        _subs=len(re.findall(r"(?mi)^\s*(?:Public\s+|Private\s+)?(?:Sub|Function)\s+\w+",text))
        _ends=len(re.findall(r"(?mi)^\s*End\s+(?:Sub|Function)\s*$",text))
        chk("frm_code_proc_balance",_subs==_ends,
            f"{fname} proc {_subs} end {_ends}")
        _pnames=re.findall(
            r"(?mi)^\s*(?:Public\s+|Private\s+)?(?:Sub|Function)\s+(\w+)",text)
        chk("proc_names_unique",
            len(_pnames)==len({p.lower() for p in _pnames}),
            fname+" dup proc "+str(_pnames))
        for _lm in re.finditer(
                r'(?mi)^\s*Declare\s+(?:Sub|Function)\s+\w+\s+Lib\s+"([^"]+)"',text):
            chk("declare_lib_name_format",
                bool(re.fullmatch(r"[\w .\\:-]+",_lm.group(1))),
                fname+" Lib "+_lm.group(1))
        for _dm in re.finditer(r"(?mi)^\s*Declare\s+(?:Sub|Function)\b.*$",text):
            chk("declare_has_lib",bool(re.search(r'(?i)\bLib\s+"',_dm.group(0))),
                fname+" declare no Lib: "+_dm.group(0)[:60])
            if re.search(r"(?i)\bAlias\b",_dm.group(0)):
                chk("declare_alias_format",bool(re.search(
                    r'(?i)\bAlias\s+"[^"]+"',_dm.group(0))),
                    fname+" Alias unquoted: "+_dm.group(0)[:60])
        for _om2 in re.finditer(r"(?m)^Object = .*$",text):
            chk("frm_object_line_format",bool(re.fullmatch(
                r'Object = "\{[0-9A-Fa-f-]{36}\}#\d+\.\d+#\d+"; "[^"]+"',
                _om2.group(0).strip())),fname+" "+_om2.group(0)[:70])
        _types=len(re.findall(r"(?mi)^\s*(?:Public\s+|Private\s+)?Type\s+\w+",text))
        _etypes=len(re.findall(r"(?mi)^\s*End\s+Type\s*$",text))
        _enums=len(re.findall(r"(?mi)^\s*(?:Public\s+|Private\s+)?Enum\s+\w+",text))
        _eenums=len(re.findall(r"(?mi)^\s*End\s+Enum\s*$",text))
        chk("frm_type_enum_balance",_types==_etypes and _enums==_eenums,
            f"{fname} Type {_types}/{_etypes} Enum {_enums}/{_eenums}")
        _attr_pos=[m.start() for m in re.finditer(r"(?m)^Attribute ",text)]
        _proc_pos=[m.start() for m in re.finditer(
            r"(?mi)^\s*(?:Public\s+|Private\s+)?(?:Sub|Function)\s+\w+",text)]
        if _attr_pos and _proc_pos:
            chk("frm_attribute_before_code",max(_attr_pos)<min(_proc_pos),
                fname+" Attribute after proc")
        for _hm in re.finditer(r"\.frx\"?\s*:\s*([0-9A-Fa-f]+)",text,re.I):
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
        # v34-C: 設計屬性字母序（真 designer FRM 220/220 區塊；
        # BeginProperty 以 Font 為鍵）、FRX offset 單調遞增
        # （designer 循序寫入，稽核 732/732 檔）、設計段 Index
        # 整數、程式碼字串字面值閉合（每檔 1 項）
        _alpha_stack=[]; _frx_offs=[]
        for _ln in flines:
            _s=_ln.strip()
            if _s.startswith("BeginProperty"):
                _alpha_stack.append(None); continue  # Font 欄序非字母序
            if re.match(r"Begin\s+\S+\s+\S+\s*$",_s):
                _alpha_stack.append([]); continue
            if _s in ("End","EndProperty"):
                if _alpha_stack:
                    _props=_alpha_stack.pop()
                    if _props is not None and len(_props)>=2:
                        chk("frm_design_props_alpha",
                            _props==sorted(_props,key=str.lower),
                            fname+" props not alpha "+str(_props[:6]))
                continue
            _pm2=re.match(r"([A-Za-z_]\w*)\s*=\s*(.*)$",_s)
            if _pm2 and _alpha_stack and _alpha_stack[-1] is not None:
                _alpha_stack[-1].append(_pm2.group(1))
                if _pm2.group(1)=="Index":
                    chk("frm_index_integer",
                        bool(re.fullmatch(r"-?\d+",
                             _pm2.group(2).split("'")[0].strip())),
                        fname+" Index="+_pm2.group(2)[:30])
            _fm2=re.search(r'\.frx":([0-9A-Fa-f]+)',_s,re.I) or re.search(r"\.FRX:([0-9A-Fa-f]+)",_s)
            if _fm2: _frx_offs.append(int(_fm2.group(1),16))
        if _frx_offs:
            chk("frx_offset_monotonic",_frx_offs==sorted(_frx_offs),
                fname+" frx offsets not monotonic")
        chk("code_string_literals_closed",
            _strings_closed(text),fname+" unclosed string literal")
        for _am2 in re.finditer(r"(?m)^Attribute .*$",text):
            chk("frm_attribute_value_format",
                bool(re.fullmatch(
                    r'Attribute VB_(Name = "[^"]+"|'
                    r'GlobalNameSpace = False|Creatable = False|'
                    r'PredeclaredId = True|Exposed = False)',
                    _am2.group(0).strip())),
                fname+" "+_am2.group(0)[:70])
        for _om3 in re.finditer(r'(?m)^Object = "\{([0-9A-Fa-f-]{36})\}',text):
            chk("frm_object_guid_uppercase",
                _om3.group(1)==_om3.group(1).upper(),
                fname+" Object GUID "+_om3.group(1))
        # v30-C: TabIndex 唯一以同容器為範圍（Frame/PictureBox
        # 子控制項 tab order 獨立；全表單口徑誤判跨容器重複）
        _tab_stack=[]; _tab_seen={}
        for _ln in flines:
            _s=_ln.strip()
            _bm=re.match(r"Begin\s+(\S+)\s+(\S+)\s*$",_s)
            if _bm:
                _tab_stack.append(_bm.group(2)); continue
            if _s=="End" and _tab_stack:
                _tab_stack.pop(); continue
            _tm2=re.match(r"TabIndex\s*=\s*(-?\d+)",_s)
            if _tm2 and len(_tab_stack)>=2:
                _parent="/".join(_tab_stack[:-1])
                _tab_seen.setdefault(_parent,[]).append(_tm2.group(1))
        chk("frm_tabindex_unique",
            all(len(v)==len(set(v)) for v in _tab_seen.values()),
            fname+" TabIndex dup (same container)")
        for _fm in re.finditer(r"BeginProperty Font[^\n]*\n(.*?)\n\s*EndProperty",text,re.S):
            _fields=set(re.findall(r"(?m)^\s*(\w+)\s*=",_fm.group(1)))
            chk("frm_font_fields_complete",
                _fields>={"Name","Size","Charset","Weight","Underline","Italic","Strikethrough"},
                fname+" Font fields "+str(sorted(_fields)))
            # v34-C: Font 七欄 designer 序（fileformats 公開
            # 規格；稽核 1,148/1,148）
            chk("frm_font_field_order",
                re.findall(r"(?m)^\s*(\w+)\s*=",_fm.group(1))==
                ["Name","Size","Charset","Weight","Underline",
                 "Italic","Strikethrough"],
                fname+" Font field order")
            _nm=re.search(r"(?m)^\s*Name\s*=\s*(.+)$",_fm.group(1))
            if _nm: chk("font_name_quoted",
                        bool(re.fullmatch(r'"[^"]*"',_nm.group(1).strip())),
                        fname+" Font Name "+_nm.group(1)[:40])
            _cs=re.search(r"(?m)^\s*Charset\s*=\s*(\S+)",_fm.group(1))
            if _cs: chk("font_charset_numeric",_cs.group(1).isdigit(),
                        fname+" Charset "+_cs.group(1))
            if _cs and _cs.group(1).isdigit():
                chk("font_charset_range",0<=int(_cs.group(1))<=255,
                    fname+" Charset "+_cs.group(1))
        for _bm in re.finditer(r"(?m)^\s*(Enabled|Visible|Checked|Underline|Italic|Strikethrough|AutoSize|WordWrap|MultiLine|Locked|TabStop|Cancel|Default|ClipControls|ControlBox|MaxButton|MinButton|Stretch|Sorted|WindowList|KeyPreview|AutoRedraw|FontTransparent|MDIChild|NegotiateMenus|ShowInTaskbar|Moveable|HideSelection|CausesValidation|WhatsThisHelp|IntegralHeight)\s*=\s*(-?\d+)\s*('.*)?$",text):
            chk("frm_boolean_value",_bm.group(2) in ("-1","0"),f"{fname} {_bm.group(1)}={_bm.group(2)}")
        for _am in re.finditer(r"(?m)^Attribute (\w+)",text):
            chk("frm_attribute_known",_am.group(1) in
                ("VB_Name","VB_GlobalNameSpace","VB_Creatable","VB_PredeclaredId","VB_Exposed","VB_Description","VB_HelpID","VB_MemberFlags"),
                fname+" Attribute "+_am.group(1))
        for _sm in re.finditer(r"(?m)^\s*Shortcut\s*=\s*(\S+)",text):
            chk("frm_shortcut_token_format",bool(re.fullmatch(
                r"(\^[A-Z]|\+?\^?\{(F([1-9]|1[12])|INSERT|DEL|BKSP)\}|%\{BKSP\})",
                _sm.group(1))),f"{fname} Shortcut={_sm.group(1)}")
        for _tm in re.finditer(r"(?m)^\s*(TabIndex|Index)\s*=\s*(-?\d+)",text):
            chk("frm_"+_tm.group(1).lower()+"_nonnegative",
                int(_tm.group(2))>=0,f"{fname} {_tm.group(1)}={_tm.group(2)}")
        for _wm in re.finditer(r"(?m)^\s*Weight\s*=\s*(\d+)",text):
            chk("frm_font_weight_value",
                100<=int(_wm.group(1))<=900 and int(_wm.group(1))%100==0,
                f"{fname} Weight={_wm.group(1)}")
        for _zm in re.finditer(r"(?m)^\s*Size\s*=\s*([0-9.]+)",text):
            chk("frm_font_size_positive",float(_zm.group(1))>0,
                f"{fname} Size={_zm.group(1)}")
        if is_vbp:
            _attrs=re.findall(r"(?m)^Attribute (\w+)",text)
            chk("frm_attribute_set_order",_attrs==
                ["VB_Name","VB_GlobalNameSpace","VB_Creatable",
                 "VB_PredeclaredId","VB_Exposed"],fname+" attrs "+str(_attrs))
        if root:
            chk("frm_root_class_target",root[0] in
                (("VB.Form","VB.MDIForm") if is_vbp else ("Form","MDIForm")),
                f"{fname} root class {root[0]}")
        _by={}
        _root_skipped=False
        for _nm,_cl,_ix in nodes:
            # v36-C: 只排除根表單本身一筆; 與表單同名之控制項
            # (DISKERS Label Progress) 仍入同名統計, 不全排除
            if root and not _root_skipped and _nm==root[1].lower() \
                    and _cl==root[0]:
                _root_skipped=True; continue
            _by.setdefault(_nm,[]).append((_cl,_ix))
        for _nm,_ns in _by.items():
            if len(_ns)>1:
                chk("frm_dup_name_index_valid",
                    all(_ix is not None for _cl,_ix in _ns)
                    and len({_ix for _cl,_ix in _ns})==len(_ns)
                    and len({_cl for _cl,_ix in _ns})==1,
                    f"{fname} dup {_nm} {_ns}")
        for _om in re.finditer(r'(?m)^Object = "\{([0-9A-Fa-f-]{36})\}',text):
            frm_object_guids.append(_om.group(1).upper())
        if root: roots.append(root[1])
        # 同名控制項必須有 Index (此處只查: 同名>1 時 FRM 內須出現 Index 行數>=同名數-? 保守: 記錄)
        for nm,clss in names.items():
            # v36-C: 根表單名不計入控制項同名 (DISKERS Form/Label
            # 同名 Progress 為原版值, 非控制項陣列缺 Index)
            _cnt=len(clss)-(1 if root and nm==root[1].lower() else 0)
            if _cnt>1:
                idx_lines=len(re.findall(r"(?m)^\s*Index\s*=",text))
                chk("dup_name_has_index",idx_lines>=1,f"{fname} dup {nm} x{_cnt} no Index")
        # FRX 覆蓋: 記錄不重疊、無空洞、恰覆蓋全檔
        for frx_name,ivs in frx_spans.items():
            ivs.sort()
            _fp=os.path.join(out_dir,frx_name)
            if not os.path.isfile(_fp):
                _ci=[x for x in files if x.lower()==frx_name.lower()]
                _fp=os.path.join(out_dir,_ci[0]) if _ci else _fp
            fsize=os.path.getsize(_fp)
            chk("frx_starts_at_0",ivs[0][0]==0,f"{frx_name} first @{ivs[0][0]}")
            for (a0,a1,_),(b0,b1,_) in zip(ivs,ivs[1:]):
                chk("frx_no_gap_overlap",a1==b0,f"{frx_name} gap/overlap {a1}..{b0}")
            chk("frx_exact_coverage",ivs[-1][1]==fsize,
                f"{frx_name} covered {ivs[-1][1]} != size {fsize}")
    for f in bas_files:
        path=os.path.join(out_dir,f)
        if not os.path.isfile(path): continue
        data=open(path,"rb").read(); text=_text_checks(chk,f,data)
        chk("bas_crlf",_lines_crlf(data),f+" not CRLF")
        chk("bas_line_length",  # v37-C 同 frm_line_length
            all(len(x.rstrip("\r"))<=1024
                for x in text.split("\n")),f+" line>1024")
        chk("code_string_literals_closed",
            _strings_closed(text),f+" unclosed string literal")
        for _dm in re.finditer(r"(?mi)^\s*Declare\s+(?:Sub|Function)\b.*$",text):
            chk("declare_has_lib",bool(re.search(r'(?i)\bLib\s+"',_dm.group(0))),
                f+" declare no Lib: "+_dm.group(0)[:60])
        if is_vbp:
            chk("bas_attribute_name",bool(re.search(r'Attribute VB_Name = "[^"]+"',text)),f+" no VB_Name")
            _fl=text.split("\n")  # v34-C: 0x85 非行界
            chk("bas_attribute_first_line",bool(_fl) and bool(re.match(
                r'Attribute VB_Name = "[^"]+"$',_fl[0].strip())),
                f+" first line not Attribute")
            _am=re.search(r'Attribute VB_Name = "([^"]+)"',text)
            if _am and f in bas_module_names:
                chk("vbp_module_name_matches_bas",
                    _am.group(1)==bas_module_names[f],
                    f"{f} VB_Name {_am.group(1)} != Module {bas_module_names[f]}")
        subs=len(re.findall(r"(?mi)^\s*(?:Public\s+|Private\s+)?(?:Sub|Function)\s+\w+",text))
        ends=len(re.findall(r"(?mi)^\s*End\s+(?:Sub|Function)\s*$",text))
        chk("bas_proc_balance",subs==ends,f"{f} proc {subs} end {ends}")
        _pnames=re.findall(
            r"(?mi)^\s*(?:Public\s+|Private\s+)?(?:Sub|Function)\s+(\w+)",text)
        chk("proc_names_unique",
            len(_pnames)==len({p.lower() for p in _pnames}),
            f+" dup proc "+str(_pnames))
        for _lm in re.finditer(
                r'(?mi)^\s*Declare\s+(?:Sub|Function)\s+\w+\s+Lib\s+"([^"]+)"',text):
            chk("declare_lib_name_format",
                bool(re.fullmatch(r"[\w .\\:-]+",_lm.group(1))),
                f+" Lib "+_lm.group(1))
        for _am2 in re.finditer(r"(?m)^Attribute (\w+)",text):
            chk("bas_attribute_known",_am2.group(1) in
                ("VB_Name","VB_GlobalNameSpace","VB_Creatable",
                 "VB_PredeclaredId","VB_Exposed","VB_Description",
                 "VB_HelpID","VB_MemberFlags"),
                f+" Attribute "+_am2.group(1))
        _types=len(re.findall(r"(?mi)^\s*(?:Public\s+|Private\s+)?Type\s+\w+",text))
        _etypes=len(re.findall(r"(?mi)^\s*End\s+Type\s*$",text))
        _enums=len(re.findall(r"(?mi)^\s*(?:Public\s+|Private\s+)?Enum\s+\w+",text))
        _eenums=len(re.findall(r"(?mi)^\s*End\s+Enum\s*$",text))
        chk("bas_type_enum_balance",_types==_etypes and _enums==_eenums,
            f"{f} Type {_types}/{_etypes} Enum {_enums}/{_eenums}")
        for _dm in re.finditer(r"(?mi)^\s*Declare\s+(?:Sub|Function)\b.*$",text):
            if re.search(r"(?i)\bAlias\b",_dm.group(0)):
                chk("declare_alias_format",bool(re.search(
                    r'(?i)\bAlias\s+"[^"]+"',_dm.group(0))),
                    f+" Alias unquoted: "+_dm.group(0)[:60])
    if roots:
        if "IconForm" in meta: chk("iconform_is_first_form",meta["IconForm"]==roots[0],
                                   f"IconForm {meta['IconForm']} != {roots[0]}")
        if "Startup" in meta: chk("startup_is_first_form",meta["Startup"]==roots[0],
                                  f"Startup {meta['Startup']} != {roots[0]}")
        chk("frm_root_names_unique",len(roots)==len(set(x.lower() for x in roots)),"root dup")
        if "Startup" in meta:
            chk("startup_known_target",meta["Startup"]=="Sub Main" or meta["Startup"] in roots,
                "Startup "+meta["Startup"])
        if "IconForm" in meta:
            chk("iconform_known_target",meta["IconForm"] in roots,"IconForm "+meta["IconForm"])
    for _f in files:
        if _f.lower().endswith(".frx"):
            chk("frx_no_orphan",_f.lower() in referenced_frx,"orphan FRX "+_f)
    for _g in frm_object_guids:
        chk("frm_object_in_vbp",_g in vbp_object_guids,"FRM Object not in VBP "+_g)
    # v38-C: 專案層名稱唯一 (每專案各計1項避免灌分母; 模組名:
    # VBP Module= 名 / BAS Attribute VB_Name / MAK 以 BAS 檔名
    # stem 為代理明標; 稽核 audit_fields_v38 碰撞 0)
    _mod_names=set()
    for _bf in bas_files:
        _mod_names.add(os.path.splitext(os.path.basename(_bf))[0].lower())
        if _bf in bas_module_names:
            _mod_names.add(bas_module_names[_bf].lower())
        _bp=os.path.join(out_dir,_bf)
        if os.path.isfile(_bp):
            _bt=_decode_text(open(_bp,"rb").read())
            _bm=re.search(r'Attribute VB_Name = "([^"]+)"',_bt)
            if _bm: _mod_names.add(_bm.group(1).lower())
    _root_set={x.lower() for x in roots}
    chk("proj_form_module_name_unique",
        not (_root_set & _mod_names),
        "form/module same name "+str(_root_set & _mod_names))
    chk("proj_control_module_name_unique",
        not ((_all_ctrl_names-_root_set) & _mod_names),
        "control/module same name "+
        str((_all_ctrl_names-_root_set) & _mod_names))
    total=sum(c["total"] for c in checks.values()); ok=sum(c["ok"] for c in checks.values())
    return {"project_file":pf,"target":"VB6" if is_vbp else "VB2/VB3","meta":meta,
            "roots":roots,"checks":checks,"errors":errors,
            "consistency":round(ok/total,4) if total else None}
def _picture_magic(rec,is_vbp):
    """FRX 圖片記錄 payload 魔數：BMP BM、ICO/CUR 00 00 01/02 00、
    GIF8、WMF placeable D7 CD C6 9A、JPEG FF D8。VB6 lt 記錄
    表頭 12B、StdPicture CLSID 16B 後為 payload；VB2/3 u32 長度後。"""
    payload=rec
    if is_vbp and payload[4:6]==b"lt":
        payload=payload[12:]
    elif is_vbp:
        payload=payload[4:]
        clsids=(bytes.fromhex("0452e30b918fce119de300aa004bb851"),)
        if payload[:16] in clsids: payload=payload[16:]
    else:
        payload=payload[4:]
    if len(payload)>=4 and struct.unpack_from("<I",payload)[0] in (12,40,108,124):
        return True  # DIB (BITMAPINFOHEADER)
    return (payload[:2]==b"BM" or payload[:4] in
            (b"\x00\x00\x01\x00",b"\x00\x00\x02\x00",
             b"GIF8",b"\xd7\xcd\xc6\x9a") or payload[:2]==b"\xff\xd8")
def _frx_record_len(data,off,is_vbp,prop):
    """回記錄總長或 None。VB2/3: u32 len+payload; VB6 lt: u32(len+8)+lt+u32 len+payload;
    VB6 StdPicture: u32(16+len)+CLSID+payload; VB6 Text: u8/u16 len; 字串: u32 len+bytes;
    List: u16 count+u16 max+逐項; ItemData: u16 count+i32逐項。"""
    try:
        if off<0 or off>=len(data): return None
        if not is_vbp:
            ln=struct.unpack_from("<I",data,off)[0]
            return 4+ln if off+4+ln<=len(data) else None
        if prop=="Text":
            ln=data[off]
            if ln==0xFF:
                ln=struct.unpack_from("<H",data,off+1)[0]; return 3+ln if off+3+ln<=len(data) else None
            return 1+ln if off+1+ln<=len(data) else None
        if prop=="List":
            cnt=struct.unpack_from("<H",data,off)[0]; pos=off+4
            for _ in range(cnt):
                ln=struct.unpack_from("<H",data,pos)[0]; pos+=2+ln
            return pos-off if pos<=len(data) else None
        if prop=="ItemData":
            cnt=struct.unpack_from("<H",data,off)[0]; return 2+4*cnt if off+2+4*cnt<=len(data) else None
        total=struct.unpack_from("<I",data,off)[0]
        if data[off+4:off+6]==b"lt":
            ln=struct.unpack_from("<I",data,off+8)[0]
            return 12+ln if total==ln+8 and off+12+ln<=len(data) else None
        # StdPicture CLSID {0BE35204-8F91-11CE-9DE3-00AA004BB851}
        # 小端序（v27-C 更正 v26 誤值 0435e30b…e3d9）
        clsid=bytes.fromhex("0452e30b918fce119de300aa004bb851")
        if data[off+4:off+20]==clsid:
            return 4+total if off+4+total<=len(data) else None
        if re.search(r"Picture|Icon|Bitmap|^Pic",prop):
            return None  # VB6 圖片非 lt 者必須帶正確 CLSID
        # caption-string u32
        return 4+total if off+4+total<=len(data) else None
    except Exception:
        return None
