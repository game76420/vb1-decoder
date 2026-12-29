#!/usr/bin/env python3
"""strict_checker_v27 由 v26 擴項：CLSID 更正 + v27-C 新檢查。"""
import os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 "strict_checker_v27.py")
src = open(P, encoding="utf-8").read(); orig = src
def rep(old, new, n=1):
    global src
    c = src.count(old)
    assert c == n, f"count {c} != {n} for {old[:80]!r}"
    src = src.replace(old, new)

rep('"""匯出專案嚴格結構檢查器（v26-D 擴項版，獨立於解碼器 parse_exported_project）。',
    '"""匯出專案嚴格結構檢查器（v27-C 擴項版，獨立於解碼器 parse_exported_project）。\n'
    'v27-C 擴項：Shortcut 文字 token（非數值）、VB6 BAS 首行\n'
    'Attribute、VBP 設計器欄位齊全+meta 引號、FRX $ 字串前綴、\n'
    'FRX 無孤兒、FRM Object ⊆ VBP Object、TabIndex/Index 非負、\n'
    'Font Weight/Size 值域、Attribute 五欄順序、根類別目標一致、\n'
    '同名控制項 Index 全有/唯一/同類別、StdPicture CLSID 更正\n'
    '（v26 _frx_record_len 誤用 0435e30b…e3d9，正確小端序\n'
    '0452e30b918fce119de300aa004bb851；圖片記錄非 lt 者必須\n'
    '帶正確 CLSID，錯誤 CLSID 不再被 caption-string 路徑掩蓋）。\n'
    '依據: 公開 FRM/VBP/BAS 格式範例（fileformats.org、vb6parse\n'
    'ShortCut、twinBASIC MenuAccelConstants、VB6 FRX $ 字串參照\n'
    '範例）+ 語料真 MAK/FRM。')

# VBP 行解析：區段標頭 + (tm) key；收集 Object GUID 與 Module 名
rep('''    form_files=[]; bas_files=[]; vbx=[]; meta={}''',
    '''    form_files=[]; bas_files=[]; vbx=[]; meta={}
    vbp_object_guids=[]; bas_module_names={}; frm_object_guids=[]
    referenced_frx=set()''')
rep('''            m=re.match(r"Module=([^;]+);\\s*(.+)$",ln)
            if m: bas_files.append(m.group(2).strip()); continue''',
    '''            m=re.match(r"Module=([^;]+);\\s*(.+)$",ln)
            if m:
                bas_files.append(m.group(2).strip())
                bas_module_names[m.group(2).strip()]=m.group(1).strip()
                continue''')
rep('''            if ln.startswith("Object="):
                chk("vbp_object_format",bool(re.match(
                    r'Object=\\{[0-9A-Fa-f-]{36}\\}#\\d+\\.\\d+#\\d+;\\s*\\S+\\.OCX$',ln,re.I)),ln); continue''',
    '''            if ln.startswith("Object="):
                chk("vbp_object_format",bool(re.match(
                    r'Object=\\{[0-9A-Fa-f-]{36}\\}#\\d+\\.\\d+#\\d+;\\s*\\S+\\.OCX$',ln,re.I)),ln)
                _gm=re.search(r"\\{([0-9A-Fa-f-]{36})\\}",ln)
                if _gm: vbp_object_guids.append(_gm.group(1).upper())
                continue
            if ln.startswith("[") and ln.endswith("]"):
                chk("vbp_section_known",ln=="[MS Transaction Server]",ln); continue''')
rep('''            m=re.match(r"(\\w+)=(.*)$",ln)
            if m: meta[m.group(1)]=m.group(2).strip().strip('"')
            else: chk("vbp_line_known",False,"unknown VBP line: "+ln)''',
    '''            m=re.match(r"([\\w()]+)=(.*)$",ln)
            if m: meta[m.group(1)]=m.group(2).strip().strip('"')
            else: chk("vbp_line_known",False,"unknown VBP line: "+ln)''')

# VBP 設計器欄位 + meta 引號
rep('''    if is_vbp:
        for k in ("Type","Name","Startup","IconForm","Title","ExeName32"):
            chk("vbp_meta_"+k,k in meta,f"VBP missing {k}")
    else:
        for k in ("ProjWinSize","ProjWinShow","Title","ExeName"):  # IconForm 真檔可缺 (SCROLL-1)
            chk("mak_meta_"+k,k in meta,f"MAK missing {k}")''',
    '''    if is_vbp:
        for k in ("Type","Name","Startup","IconForm","Title","ExeName32"):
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
             "Name","HelpContextID","CompatibleMode") if is_vbp else \\
            ("IconForm","Title","ExeName")
    for _ln in lines:
        _km=re.match(r"([\\w()]+)=(.*)$",_ln)
        if _km and _km.group(1) in _quoted:
            chk("project_meta_quoting",
                bool(re.fullmatch(r'"[^"]*"',_km.group(2).strip())),_ln)
        elif _km and _km.group(1) in ("ProjWinSize","ProjWinShow","MajorVer",
                                      "MinorVer","RevisionVer","AutoIncrementVer"):
            chk("project_meta_quoting",not _km.group(2).strip().startswith('"'),_ln)''')

# 節點追蹤（同名 Index 有效）
rep('''        stack=[]  # (class, set(props)) v25-D 重複屬性檢查''',
    '''        stack=[]  # [class, set(props), name, Index值] v27-C 節點追蹤
        nodes=[]  # (name_lower, class, Index值)''')
rep('''                names.setdefault(name.lower(),[]).append(cls)
                stack.append((cls,set()))''',
    '''                names.setdefault(name.lower(),[]).append(cls)
                stack.append([cls,set(),name,None])''')
rep('''            if s=="End":
                depth-=1; chk("frm_end_balance",depth>=0,fname+" End underflow")
                if stack: stack.pop()''',
    '''            if s=="End":
                depth-=1; chk("frm_end_balance",depth>=0,fname+" End underflow")
                if stack:
                    _n=stack.pop(); nodes.append((_n[2].lower(),_n[0],_n[3]))''')
rep('''                stack.append(("BeginProperty",set()))''',
    '''                stack.append(["BeginProperty",set(),parts[1] if len(parts)>1 else "",None])''')
rep('''                if stack:
                    chk("frm_no_duplicate_props",prop not in stack[-1][1],f"{fname} dup {stack[-1][0]}.{prop}")
                    stack[-1][1].add(prop)''',
    '''                if stack:
                    chk("frm_no_duplicate_props",prop not in stack[-1][1],f"{fname} dup {stack[-1][0]}.{prop}")
                    stack[-1][1].add(prop)
                    if prop=="Index": stack[-1][3]=val.split("'")[0].strip()''')

# FRX $ 前綴
rep("""                fm=re.fullmatch(r'(?:"([^"]+\\.frx)":([0-9A-Fa-f]+)|(\\S+\\.FRX):([0-9A-Fa-f]+))(\\s+\\'.*)?',val,re.I)
                if fm:
                    quoted=fm.group(1) is not None
                    chk("frx_ref_quoting",quoted==is_vbp,f"{fname} {prop} quoting")
                    frx_name=fm.group(1) or fm.group(3); off=int(fm.group(2) or fm.group(4),16)""",
    """                fm=re.fullmatch(r'(\\$)?(?:"([^"]+\\.frx)":([0-9A-Fa-f]+)|(\\S+\\.FRX):([0-9A-Fa-f]+))(\\s+\\'.*)?',val,re.I)
                if fm:
                    quoted=fm.group(2) is not None
                    chk("frx_ref_quoting",quoted==is_vbp,f"{fname} {prop} quoting")
                    _is_str=not (re.search(r"Picture|Icon|Bitmap|^Pic",prop)
                                 or prop in ("Text","List","ItemData"))
                    chk("frx_string_dollar_prefix",
                        (fm.group(1) is not None)==(is_vbp and _is_str),
                        f"{fname} {prop} $ prefix")
                    frx_name=fm.group(2) or fm.group(4); off=int(fm.group(3) or fm.group(5),16)
                    referenced_frx.add(frx_name.lower())""")

# 表單層新檢查（接在 frm_attribute_known 後）
rep('''        if root: roots.append(root[1])''',
    '''        for _sm in re.finditer(r"(?m)^\\s*Shortcut\\s*=\\s*(\\S+)",text):
            chk("frm_shortcut_token_format",bool(re.fullmatch(
                r"(\\^[A-Z]|\\+?\\^?\\{(F([1-9]|1[12])|INSERT|DEL|BKSP)\\}|%\\{BKSP\\})",
                _sm.group(1))),f"{fname} Shortcut={_sm.group(1)}")
        for _tm in re.finditer(r"(?m)^\\s*(TabIndex|Index)\\s*=\\s*(-?\\d+)",text):
            chk("frm_"+_tm.group(1).lower()+"_nonnegative",
                int(_tm.group(2))>=0,f"{fname} {_tm.group(1)}={_tm.group(2)}")
        for _wm in re.finditer(r"(?m)^\\s*Weight\\s*=\\s*(\\d+)",text):
            chk("frm_font_weight_value",
                100<=int(_wm.group(1))<=900 and int(_wm.group(1))%100==0,
                f"{fname} Weight={_wm.group(1)}")
        for _zm in re.finditer(r"(?m)^\\s*Size\\s*=\\s*([0-9.]+)",text):
            chk("frm_font_size_positive",float(_zm.group(1))>0,
                f"{fname} Size={_zm.group(1)}")
        if is_vbp:
            _attrs=re.findall(r"(?m)^Attribute (\\w+)",text)
            chk("frm_attribute_set_order",_attrs==
                ["VB_Name","VB_GlobalNameSpace","VB_Creatable",
                 "VB_PredeclaredId","VB_Exposed"],fname+" attrs "+str(_attrs))
        if root:
            chk("frm_root_class_target",root[0] in
                (("VB.Form","VB.MDIForm") if is_vbp else ("Form","MDIForm")),
                f"{fname} root class {root[0]}")
        _by={}
        for _nm,_cl,_ix in nodes:
            if root and _nm==root[1].lower(): continue
            _by.setdefault(_nm,[]).append((_cl,_ix))
        for _nm,_ns in _by.items():
            if len(_ns)>1:
                chk("frm_dup_name_index_valid",
                    all(_ix is not None for _cl,_ix in _ns)
                    and len({_ix for _cl,_ix in _ns})==len(_ns)
                    and len({_cl for _cl,_ix in _ns})==1,
                    f"{fname} dup {_nm} {_ns}")
        for _om in re.finditer(r'(?m)^Object = "\\{([0-9A-Fa-f-]{36})\\}',text):
            frm_object_guids.append(_om.group(1).upper())
        if root: roots.append(root[1])''')

# BAS 首行 + Module 名一致
rep('''        if is_vbp:
            chk("bas_attribute_name",bool(re.search(r'Attribute VB_Name = "[^"]+"',text)),f+" no VB_Name")''',
    '''        if is_vbp:
            chk("bas_attribute_name",bool(re.search(r'Attribute VB_Name = "[^"]+"',text)),f+" no VB_Name")
            _fl=text.splitlines()
            chk("bas_attribute_first_line",bool(_fl) and bool(re.match(
                r'Attribute VB_Name = "[^"]+"$',_fl[0].strip())),
                f+" first line not Attribute")
            _am=re.search(r'Attribute VB_Name = "([^"]+)"',text)
            if _am and f in bas_module_names:
                chk("vbp_module_name_matches_bas",
                    _am.group(1)==bas_module_names[f],
                    f"{f} VB_Name {_am.group(1)} != Module {bas_module_names[f]}")''')

# 孤兒 FRX + FRM Object ⊆ VBP
rep('''    total=sum(c["total"] for c in checks.values()); ok=sum(c["ok"] for c in checks.values())''',
    '''    for _f in files:
        if _f.lower().endswith(".frx"):
            chk("frx_no_orphan",_f.lower() in referenced_frx,"orphan FRX "+_f)
    for _g in frm_object_guids:
        chk("frm_object_in_vbp",_g in vbp_object_guids,"FRM Object not in VBP "+_g)
    total=sum(c["total"] for c in checks.values()); ok=sum(c["ok"] for c in checks.values())''')

# CLSID 更正 + 圖片記錄嚴格
rep('''        # StdPicture CLSID {0BE35204-8F91-11CE-9DE3-00AA004BB851} 小端
        clsid=bytes.fromhex("0435e30b918fce11e3d900aa004bb851")
        # 注意: 實際儲存序由匯出端決定, 兩種序皆接受但記錄長須自洽
        if data[off+4:off+20] in (clsid,bytes.fromhex("04e3350b918fce11e3d900aa004bb851")):
            return 4+total if off+4+total<=len(data) else None''',
    '''        # StdPicture CLSID {0BE35204-8F91-11CE-9DE3-00AA004BB851}
        # 小端序（v27-C 更正 v26 誤值 0435e30b…e3d9）
        clsid=bytes.fromhex("0452e30b918fce119de300aa004bb851")
        if data[off+4:off+20]==clsid:
            return 4+total if off+4+total<=len(data) else None
        if re.search(r"Picture|Icon|Bitmap|^Pic",prop):
            return None  # VB6 圖片非 lt 者必須帶正確 CLSID''')

open(P, "w", encoding="utf-8").write(src)
print("strict edits ok, delta", len(src) - len(orig))
