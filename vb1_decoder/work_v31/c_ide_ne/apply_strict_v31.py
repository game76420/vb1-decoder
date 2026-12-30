src=open('strict_checker_v31.py',encoding='utf-8').read()
src=src.replace('"""匯出專案嚴格結構檢查器（v30-C 版，獨立於解碼器 parse_exported_project）。',
'''"""匯出專案嚴格結構檢查器（v31-C 版，獨立於解碼器 parse_exported_project）。
v31-C 擴項（127->137 種）：VERSION 首行、Object 在 Begin 前、
幾何屬性數值、顏色屬性格式+符號常數須有 Const 定義（BONDS
BKGNDGRAY 證據）、Font Name 引號/Charset 數值、程序名同檔唯一、
Declare Lib 名格式、專案清單表單在模組前。依據：151 支 v30
匯出稽核（幾何 38,732/38,732、顏色 13,069 數值/&H + 3 符號
常數皆有定義、Font 872/872、Object/VERSION 1,035/1,035、
程序名 1,035/1,035、表單在模組前 151/151）。IDE 實開未測。''')
# const pre-scan + forms-before-modules: insert after listed/orphan block
old='''    listed={x.lower() for x in form_files+bas_files}'''
new='''    # v31-C: 專案清單表單在模組前（151/151 稽核）
    _kinds=[]
    for _ln in lines:
        if re.search(r"\\.FRM$",_ln,re.I) or _ln.startswith(("Form=","MDIForm=")): _kinds.append("F")
        elif re.search(r"\\.BAS$",_ln,re.I) or _ln.startswith("Module="): _kinds.append("B")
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
                r"(?mi)^\\s*(?:Public\\s+|Private\\s+)?Const\\s+(\\w+)",_t))
    listed={x.lower() for x in form_files+bas_files}'''
assert old in src; src=src.replace(old,new,1)

# FRM version first line + object before begin: after frm_version_line chk
old='''        chk("frm_version_line",vm is not None,fname+" no VERSION")'''
new='''        chk("frm_version_line",vm is not None,fname+" no VERSION")
        chk("frm_version_first_line",
            bool(flines) and flines[0].strip().startswith("VERSION "),
            fname+" VERSION not first line")
        _fb=next((i for i,l in enumerate(flines)
                  if l.strip().startswith("Begin ")),len(flines))
        chk("frm_object_before_begin",
            all(i<_fb for i,l in enumerate(flines)
                if l.strip().startswith("Object =")),
            fname+" Object after Begin")'''
assert old in src; src=src.replace(old,new,1)

# geometry/color props: after enum_prop_integer block
old='''                if val.startswith("&H"):'''
new='''                if prop in ("Left","Top","ClientLeft","ClientTop",
                            "ClientWidth","ClientHeight"):
                    chk("geom_prop_numeric",
                        bool(re.fullmatch(r"-?\\d+(\\.\\d+)?",_v0)),
                        f"{fname} {prop}={_v0[:30]}")
                if prop in ("BackColor","ForeColor","FillColor",
                            "BorderColor"):
                    _is_const=bool(re.fullmatch(r"[A-Za-z_]\\w*",_v0))
                    chk("color_prop_format",
                        bool(re.fullmatch(r"&H[0-9A-Fa-f]+&?|-?\\d+",_v0))
                        or _is_const,
                        f"{fname} {prop}={_v0[:30]}")
                    if _is_const:
                        chk("frm_color_const_defined",
                            _v0.upper() in _const_names,
                            f"{fname} {prop}={_v0} no Const")
                if val.startswith("&H"):'''
assert old in src; src=src.replace(old,new,1)

# font name/charset + proc unique + declare lib: extend font fields block
old='''            chk("frm_font_fields_complete",
                _fields>={"Name","Size","Charset","Weight","Underline","Italic","Strikethrough"},
                fname+" Font fields "+str(sorted(_fields)))'''
new='''            chk("frm_font_fields_complete",
                _fields>={"Name","Size","Charset","Weight","Underline","Italic","Strikethrough"},
                fname+" Font fields "+str(sorted(_fields)))
            _nm=re.search(r"(?m)^\\s*Name\\s*=\\s*(.+)$",_fm.group(1))
            if _nm: chk("font_name_quoted",
                        bool(re.fullmatch(r'"[^"]*"',_nm.group(1).strip())),
                        fname+" Font Name "+_nm.group(1)[:40])
            _cs=re.search(r"(?m)^\\s*Charset\\s*=\\s*(\\S+)",_fm.group(1))
            if _cs: chk("font_charset_numeric",_cs.group(1).isdigit(),
                        fname+" Charset "+_cs.group(1))'''
assert old in src; src=src.replace(old,new,1)

old='''        chk("frm_code_proc_balance",_subs==_ends,
            f"{fname} proc {_subs} end {_ends}")'''
new='''        chk("frm_code_proc_balance",_subs==_ends,
            f"{fname} proc {_subs} end {_ends}")
        _pnames=re.findall(
            r"(?mi)^\\s*(?:Public\\s+|Private\\s+)?(?:Sub|Function)\\s+(\\w+)",text)
        chk("proc_names_unique",
            len(_pnames)==len({p.lower() for p in _pnames}),
            fname+" dup proc "+str(_pnames))
        for _lm in re.finditer(
                r'(?mi)^\\s*Declare\\s+(?:Sub|Function)\\s+\\w+\\s+Lib\\s+"([^"]+)"',text):
            chk("declare_lib_name_format",
                bool(re.fullmatch(r"[\\w .\\\\:-]+",_lm.group(1))),
                fname+" Lib "+_lm.group(1))'''
assert old in src; src=src.replace(old,new,1)

# BAS proc unique + declare lib
old='''        chk("bas_proc_balance",subs==ends,f"{f} proc {subs} end {ends}")'''
new='''        chk("bas_proc_balance",subs==ends,f"{f} proc {subs} end {ends}")
        _pnames=re.findall(
            r"(?mi)^\\s*(?:Public\\s+|Private\\s+)?(?:Sub|Function)\\s+(\\w+)",text)
        chk("proc_names_unique",
            len(_pnames)==len({p.lower() for p in _pnames}),
            f+" dup proc "+str(_pnames))
        for _lm in re.finditer(
                r'(?mi)^\\s*Declare\\s+(?:Sub|Function)\\s+\\w+\\s+Lib\\s+"([^"]+)"',text):
            chk("declare_lib_name_format",
                bool(re.fullmatch(r"[\\w .\\\\:-]+",_lm.group(1))),
                f+" Lib "+_lm.group(1))'''
assert old in src; src=src.replace(old,new,1)
open('strict_checker_v31.py','w',encoding='utf-8').write(src)
print('strict patched')
