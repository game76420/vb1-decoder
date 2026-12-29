#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""匯出專案嚴格結構檢查器（v25-D 擴項版，獨立於解碼器 parse_exported_project）。
v25-D 擴項：同區塊重複設計屬性、控制字元、Font StdFont GUID 規則
（自訂類別帶 GUID/內建不帶）、MAK/VBP meta 欄位格式、&H 色碼格式。
依據: 語料真專案 SCROLL-1.* / ATT.*（VERSION 2.00 FRM、MAK CRLF+VBX 全路徑、
FRX u32 長度記錄、參照不加引號 hex offset）+ VB6 FRM/VBP 公開格式
（VERSION 5.00、Attribute VB_Name、Object/Reference、FRX 引號參照）。
IDE 實開未測：本檢查器僅格式層級，不宣稱 IDE 可開。"""
import os, re, struct
IDENT=re.compile(r'^[A-Za-z_][A-Za-z0-9_]*$')
def _lines_crlf(data):
    if not data: return True
    return data.count(b"\n")==data.count(b"\r\n")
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
    lines=[ln.strip() for ln in raw.decode("latin1").splitlines() if ln.strip()]
    form_files=[]; bas_files=[]; vbx=[]; meta={}
    for ln in lines:
        if is_vbp:
            m=re.match(r"(Form|MDIForm)=(.+)$",ln)
            if m: form_files.append(m.group(2).strip()); continue
            m=re.match(r"Module=([^;]+);\s*(.+)$",ln)
            if m: bas_files.append(m.group(2).strip()); continue
            if ln.startswith("Object="):
                chk("vbp_object_format",bool(re.match(
                    r'Object=\{[0-9A-Fa-f-]{36}\}#\d+\.\d+#\d+;\s*\S+\.OCX$',ln,re.I)),ln); continue
            if ln.startswith("Reference="):
                chk("vbp_reference_format",bool(re.match(
                    r"Reference=\*\\G\{[0-9A-Fa-f-]{36}\}#\d+\.\d+#\d+#.+#.+",ln)),ln); continue
            m=re.match(r"(\w+)=(.*)$",ln)
            if m: meta[m.group(1)]=m.group(2).strip().strip('"')
            else: chk("vbp_line_known",False,"unknown VBP line: "+ln)
        else:
            m=re.match(r"(\w+)=\"?([^\"]*)\"?$",ln)
            if m and m.group(1) in ("ProjWinSize","ProjWinShow","IconForm","Title","ExeName","HelpFile","Name"):
                meta[m.group(1)]=m.group(2)
            elif re.search(r"\.FRM$",ln,re.I): form_files.append(ln)
            elif re.search(r"\.BAS$",ln,re.I): bas_files.append(ln)
            elif re.search(r"\.VBX$",ln,re.I):
                vbx.append(ln)
                chk("mak_vbx_line_format",bool(re.fullmatch(r"[\w .\\:-]+\.VBX",ln,re.I)),ln)
            else: chk("mak_line_known",False,"unknown MAK line: "+ln)
    chk("project_forms_nonempty",len(form_files)>0)
    chk("project_no_dup_files",len(form_files+bas_files)==len(set(x.lower() for x in form_files+bas_files)),
        "dup project files")
    chk("mak_vbx_unique",len(vbx)==len(set(x.lower() for x in vbx)),"dup VBX lines")
    for f in form_files+bas_files:
        chk("project_files_exist",os.path.isfile(os.path.join(out_dir,f)),"missing "+f)
    # 孤兒: 目錄內 FRM/BAS 必須被專案清單引用
    listed={x.lower() for x in form_files+bas_files}
    for f in files:
        if f.lower().endswith((".frm",".bas")):
            chk("no_orphan_frm_bas",f.lower() in listed,"orphan "+f)
    if is_vbp:
        for k in ("Type","Name","Startup","IconForm","Title","ExeName32"):
            chk("vbp_meta_"+k,k in meta,f"VBP missing {k}")
    else:
        for k in ("ProjWinSize","ProjWinShow","Title","ExeName"):  # IconForm 真檔可缺 (SCROLL-1)
            chk("mak_meta_"+k,k in meta,f"MAK missing {k}")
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
    roots=[]
    for fname in form_files:
        path=os.path.join(out_dir,fname)
        if not os.path.isfile(path): continue
        data=open(path,"rb").read(); text=data.decode("latin1")
        chk("frm_crlf",_lines_crlf(data),fname+" not CRLF")
        chk("frm_no_control_chars",not any(b<32 and b not in (9,10,13) for b in data),fname+" control chars")
        flines=text.splitlines()
        vm=re.match(r"VERSION (\d+\.\d+)",flines[0]) if flines else None
        chk("frm_version_line",vm is not None,fname+" no VERSION")
        if vm:
            want="5.00" if is_vbp else None
            if want: chk("frm_version_target",vm.group(1)==want,f"{fname} VERSION {vm.group(1)}")
            else: chk("frm_version_target",vm.group(1) in ("1.00","2.00"),f"{fname} VERSION {vm.group(1)}")
        # Object 標頭 (VB6) 必須在 VERSION 後、Begin 前
        depth=0; root=None; names={}; frx_spans={}; design_done=False
        stack=[]  # (class, set(props)) v25-D 重複屬性檢查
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
                chk("begin_class_ident",bool(re.fullmatch(r"[A-Za-z_][\w.]*",cls)) and ":" not in cls,
                    f"{fname} bad class {cls}")
                chk("begin_name_ident",bool(IDENT.match(name)),f"{fname} bad name {name}")
                if depth==0: root=(cls,name)
                names.setdefault(name.lower(),[]).append(cls)
                stack.append((cls,set()))
                depth+=1; continue
            if s=="End":
                depth-=1; chk("frm_end_balance",depth>=0,fname+" End underflow")
                if stack: stack.pop()
                if depth==0 and root: design_done=True
                continue
            if s.startswith("BeginProperty"):
                parts=s.split()
                if len(parts)>1 and parts[1]=="Font" and stack:
                    parent=stack[-1][0]
                    builtin=parent.startswith("VB.") or parent in ("Form","MDIForm","PictureBox","Label","Frame","CheckBox","OptionButton","ComboBox","ListBox","TextBox","CommandButton","Timer","DriveListBox","DirListBox","FileListBox","Shape","Line","Image","Data","OLE","Menu")
                    has_guid="{0BE35203-8F91-11CE-9DE3-00AA004BB851}" in s.upper()
                    chk("frm_font_guid_rule",has_guid!=builtin,f"{fname} Font GUID parent={parent} has={has_guid}")
                stack.append(("BeginProperty",set()))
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
                    stack[-1][1].add(prop)
                if val.startswith("&H"):
                    chk("frm_hex_value_format",bool(re.fullmatch(r"&H[0-9A-Fa-f]+&?(\s*'.*)?",val)),f"{fname} {prop}={val[:40]}")
                # FRX 參照
                fm=re.fullmatch(r'(?:"([^"]+\.frx)":([0-9A-Fa-f]+)|(\S+\.FRX):([0-9A-Fa-f]+))(\s+\'.*)?',val,re.I)
                if fm:
                    quoted=fm.group(1) is not None
                    chk("frx_ref_quoting",quoted==is_vbp,f"{fname} {prop} quoting")
                    frx_name=fm.group(1) or fm.group(3); off=int(fm.group(2) or fm.group(4),16)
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
        chk("frm_blocks_closed",depth==0,f"{fname} depth={depth}")
        chk("frm_root_present",root is not None,fname+" no root")
        if root: roots.append(root[1])
        # 同名控制項必須有 Index (此處只查: 同名>1 時 FRM 內須出現 Index 行數>=同名數-? 保守: 記錄)
        for nm,clss in names.items():
            if len(clss)>1:
                idx_lines=len(re.findall(r"(?m)^\s*Index\s*=",text))
                chk("dup_name_has_index",idx_lines>=1,f"{fname} dup {nm} x{len(clss)} no Index")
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
        data=open(path,"rb").read(); text=data.decode("latin1")
        chk("bas_crlf",_lines_crlf(data),f+" not CRLF")
        if is_vbp:
            chk("bas_attribute_name",bool(re.search(r'Attribute VB_Name = "[^"]+"',text)),f+" no VB_Name")
        subs=len(re.findall(r"(?mi)^\s*(?:Public\s+|Private\s+)?(?:Sub|Function)\s+\w+",text))
        ends=len(re.findall(r"(?mi)^\s*End\s+(?:Sub|Function)\s*$",text))
        chk("bas_proc_balance",subs==ends,f"{f} proc {subs} end {ends}")
    if roots:
        if "IconForm" in meta: chk("iconform_is_first_form",meta["IconForm"]==roots[0],
                                   f"IconForm {meta['IconForm']} != {roots[0]}")
        if "Startup" in meta: chk("startup_is_first_form",meta["Startup"]==roots[0],
                                  f"Startup {meta['Startup']} != {roots[0]}")
    total=sum(c["total"] for c in checks.values()); ok=sum(c["ok"] for c in checks.values())
    return {"project_file":pf,"target":"VB6" if is_vbp else "VB2/VB3","meta":meta,
            "roots":roots,"checks":checks,"errors":errors,
            "consistency":round(ok/total,4) if total else None}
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
        # StdPicture CLSID {0BE35204-8F91-11CE-9DE3-00AA004BB851} 小端
        clsid=bytes.fromhex("0435e30b918fce11e3d900aa004bb851")
        # 注意: 實際儲存序由匯出端決定, 兩種序皆接受但記錄長須自洽
        if data[off+4:off+20] in (clsid,bytes.fromhex("04e3350b918fce11e3d900aa004bb851")):
            return 4+total if off+4+total<=len(data) else None
        # caption-string u32
        return 4+total if off+4+total<=len(data) else None
    except Exception:
        return None
