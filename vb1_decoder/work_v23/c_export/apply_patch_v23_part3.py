#!/usr/bin/env python3
"""v23-C 第三部分：表單渲染/專案檔/復原報告/往返解析套用到副本。"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(HERE, "vb1_decoder.py")
src = open(path, encoding="utf-8").read()


def rep(old, new, count=1):
    global src
    assert old in src, "not found: %r" % old[:140]
    src = src.replace(old, new, count)


# --- _exp_render_form：FRX 目標、Object 標頭、OCX 類別名 ---
rep("""    frx = _ExpFrx(frx_name)""",
    """    frx = _ExpFrx(frx_name, target_vb6)""")
rep("""    lines = ["VERSION 5.00" if target_vb6 else "VERSION 2.00",
             "' [exported by vb1_decoder v22-E: pseudo-recovery,"
             " not original source; see recovery report]"]""",
    """    lines = ["VERSION 5.00" if target_vb6 else "VERSION 2.00"]
    if target_vb6:
        # 本表單用到的已對映 OCX：VB6 FRM 標頭 Object 行
        seen_ocx = []
        for ctl in form.get("controls") or []:
            ocx = _EXP_OCX_MAP.get(ctl.get("class_name") or "")
            if ocx and ocx not in seen_ocx:
                seen_ocx.append(ocx)
                lines.append('Object = "%s#%s#0"; "%s"'
                             % (ocx[1], ocx[2], ocx[3]))
    lines.append("' [exported by vb1_decoder v23-C: pseudo-recovery,"
                 " not original source; see recovery report]")""")
rep("""        begin_cls = ("VB." + cls) if target_vb6 and \\
            not cls_raw.startswith("VBX:") and cls_raw else cls""",
    """        if target_vb6 and cls_raw in _EXP_OCX_MAP:
            begin_cls = _EXP_OCX_MAP[cls_raw][0]
            notes.append("[mapped to VB6 OCX class %s]"
                         % begin_cls)
            for note in notes[-1:]:
                lines.append(f"{ind}' {note}")
        else:
            begin_cls = ("VB." + cls) if target_vb6 and \\
                not cls_raw.startswith("VBX:") and cls_raw else cls""")

# --- export_project：VBX 收集、CRLF、MAK/VBP ---
rep("""        text, frx_data = _exp_render_form(version, form, module, stats,
                                          target_vb6, fname)
        with open(os.path.join(out_dir, fname), "wb") as fh:
            fh.write(text.encode("latin1", "replace"))""",
    """        text, frx_data = _exp_render_form(version, form, module, stats,
                                          target_vb6, fname)
        with open(os.path.join(out_dir, fname), "wb") as fh:
            fh.write(text.replace("\\n", "\\r\\n")
                     .encode("latin1", "replace"))""")
rep("""        form_files.append({"form": form.get("name"), "file": fname,""",
    """        form_files.append({"form": form.get("name"), "name": base,
                           "file": fname,""")
# BAS CRLF（兩處 utf-8 寫入）
src = src.replace(
    """        with open(os.path.join(out_dir, fname), "w",
                  encoding="utf-8") as fh:
            fh.write("\\n".join(lines) + "\\n")""",
    """        with open(os.path.join(out_dir, fname), "wb") as fh:
            fh.write(("\\r\\n".join(lines) + "\\r\\n")
                     .encode("utf-8"))""")

# MAK/VBP 整段換寫
start = src.index('    proj = _exp_sanitize(os.path.splitext(')
end = src.index("    result = stats.as_dict()")
new_block = '''    proj = _exp_sanitize(os.path.splitext(
        os.path.basename(exe_path or "project"))[0], "Project")
    # VBX 引用：原專案檔案清單（exe RCDATA1）為證據；未涵蓋的
    # VBX 類別以 MODEL 盤點的類別->檔對映推定補行並明標。
    original_files = (report.get("project") or {}).get("files") or []
    vbx_files = []
    for f in original_files:
        base_f = os.path.basename(str(f)).upper()
        if base_f.endswith(".VBX") and base_f not in vbx_files:
            vbx_files.append(base_f)
    vbx_classes = sorted({ctl.get("class_name")
                          for form in forms
                          for ctl in form.get("controls") or []
                          if (ctl.get("class_name") or "")
                          .startswith("VBX:")})
    vbx_inferred = []
    for cls in vbx_classes:
        candidates = _EXP_VBX_CLASS_FILES.get(cls) or ()
        if candidates and not any(c in vbx_files for c in candidates):
            vbx_files.append(candidates[0])
            vbx_inferred.append({"class": cls, "file": candidates[0]})
    ocx_objects = []
    if target_vb6:
        for cls in vbx_classes:
            ocx = _EXP_OCX_MAP.get(cls)
            if ocx and ocx not in ocx_objects:
                ocx_objects.append(ocx)
    first_form = form_files[0]["name"] if form_files else None
    exe_name = (os.path.basename(exe_path).upper() if exe_path
                else proj.upper() + ".EXE")
    if target_vb6:
        # VB6 .vbp：Type/Reference/Object/Form/Module/IconForm/
        # Startup/HelpFile/Title/ExeName32/Name/...（公開範例格式）
        vbp = ["Type=Exe", _EXP_STDOLE_REFERENCE]
        vbp += ["Object=%s#%s#0; %s" % (o[1], o[2], o[3])
                for o in ocx_objects]
        vbp += [f"Form={f['file']}" for f in form_files]
        vbp += [f"Module={os.path.splitext(b['file'])[0]}; {b['file']}"
                for b in bas_files]
        if first_form:
            vbp += [f'IconForm="{first_form}"',
                    f'Startup="{first_form}"']
        vbp += ['HelpFile=""', f'Title="{proj}"',
                f'ExeName32="{exe_name}"', f'Name="{proj}"',
                'HelpContextID="0"', 'CompatibleMode="0"',
                "MajorVer=1", "MinorVer=0", "RevisionVer=0",
                "AutoIncrementVer=0"]
        proj_file = proj + ".vbp"
        with open(os.path.join(out_dir, proj_file), "wb") as fh:
            fh.write(("\\r\\n".join(vbp) + "\\r\\n").encode("latin1"))
    else:
        # VB2/VB3 .MAK：檔案清單（表單/BAS/裸 .VBX 行，首行表單
        # 為啟動表單）+ ProjWinSize/ProjWinShow/IconForm/Title/
        # ExeName（真 MAK 對照：SCROLL-1.MAK、VISDATA.MAK 等；
        # ProjWinSize 為生成預設值）。
        mak = [f["file"] for f in form_files]
        mak += [b["file"] for b in bas_files]
        mak += vbx_files
        mak += ["ProjWinSize=100,373,248,215", "ProjWinShow=2"]
        if first_form:
            mak.append(f'IconForm="{first_form}"')
        mak += [f'Title="{proj}"', f'ExeName="{exe_name}"']
        proj_file = proj + ".MAK"
        with open(os.path.join(out_dir, proj_file), "wb") as fh:
            fh.write(("\\r\\n".join(mak) + "\\r\\n").encode("latin1"))
'''
src = src[:start] + new_block + src[end:]

rep("""                   "original_project_files":
                       (report.get("project") or {}).get("files") or [],""",
    """                   "original_project_files": original_files,
                   "vbx_files": vbx_files,
                   "vbx_classes": vbx_classes,
                   "vbx_inferred": vbx_inferred,
                   "ocx_objects": [list(o) for o in ocx_objects],
                   "startup_form": first_form,
                   "icon_form": first_form,""")

# --- 復原報告文字更新 ---
rep('''        "# 復原報告（vb1_decoder v22-E 專案匯出）", "",''',
    '''        "# 復原報告（vb1_decoder v23-C 專案匯出）", "",''')
rep("""        f"- 圖片 {st['pictures']} 張 / {st['picture_bytes']} B 寫入 FRX"
        f"（原始 payload 串接）；無圖哨兵 {st['picture_sentinel']}\",""",
    """        f"- 圖片 {st['pictures']} 張 / {st['picture_bytes']} B 寫入 FRX"
        f"（依目標序列化記錄，見下）；無圖哨兵 {st['picture_sentinel']}",
        f"- FRX 字串記錄 {st.get('string_frx', 0)}、List/ItemData"
        f" 記錄 {st.get('list_frx', 0)}",
        f"- VBX 引用 {st.get('vbx_files') or []}"
        f"（推定補行 {st.get('vbx_inferred') or []}）；"
        f"OCX Object {st.get('ocx_objects') or []}",
        f"- 啟動/Icon 表單 {st.get('startup_form')}"
        "（第一表單，推定：原啟動表單未證實）",""")
rep("""        "- FRX 為原始圖片 payload 串接 + `\\"file.frx\\":OFFSET` 參照，"
        "非 StdPicture 序列化；未實測 VB3/VB6 IDE 載入，不宣稱可直接"
        "開啟。VBX 控制項需原 .VBX" +
        ("，VB6 無 VBX 對應，匯出僅保留類別名。" if ver == 1 else "。"),
        "- 程序本體為偽 Basic（restored 口徑見上），非原原始碼；"
        "變數/屬性描述子名（var_segN/prop_nn 等）為身分名非原名。",
        "- 專案檔未含 VBX/OCX Reference 行（格式未驗證，不捏造）；"
        "原專案引用的 .VBX/.DLL 見上方原始檔案清單。",""",
    """        "- FRX 依目標序列化：VB2/VB3 為 u32 長度+payload、參照"
        "不加引號；VB6 內建圖片為 lt 形式 12-byte 表頭、參照加"
        "引號，自訂控制項圖片為 StdPicture CLSID 形式（推定）；"
        "多行 Text/Caption/List 亦為 FRX 記錄。未實測 VB3/VB6 IDE"
        "載入，不宣稱可直接開啟。VBX 控制項需原 .VBX" +
        ("，VB6 無 VBX 對應者僅保留類別名（已對映 OCX 者除外）。"
         if ver == 1 else "（MAK 已列裸 .VBX 行）。"),
        "- 程序本體為偽 Basic（restored 口徑見上），非原原始碼；"
        "變數/屬性描述子名（var_segN/prop_nn 等）為身分名非原名。",
        "- MAK 為 VB2/VB3 格式（檔案清單+裸 .VBX 行+ProjWinSize/"
        "ProjWinShow/IconForm/Title/ExeName，ProjWinSize 生成預設）；"
        "VBP 含 stdole Reference 與已對映 OCX 的 Object 行，未對映"
        " VBX 不捏造 GUID。",""")

# --- 往返解析段插入 parse_text_frm 之後 ---
roundtrip = open(os.path.join(HERE, "roundtrip_section_v23.py"),
                 encoding="utf-8").read()
anchor = "def detect_binary_frm(data):"
assert anchor in src
src = src.replace(anchor, roundtrip.rstrip() + "\n\n\n" + anchor, 1)

# --- convert_binary_frm：CRLF + 報告文字 ---
rep("""    with open(os.path.join(out_dir, fname), "wb") as fh:
        fh.write(text.encode("latin1", "replace"))
    frx_file = None
    if frx_data:
        frx_file = os.path.splitext(fname)[0] + \\
            (".frx" if version == 1 else ".FRX")""",
    """    with open(os.path.join(out_dir, fname), "wb") as fh:
        fh.write(text.replace("\\n", "\\r\\n")
                 .encode("latin1", "replace"))
    frx_file = None
    if frx_data:
        frx_file = os.path.splitext(fname)[0] + \\
            (".frx" if version == 1 else ".FRX")""")
rep('''        "- FRX 為原始 payload 串接，IDE 載入未實測。\\n")''',
    '''        "- FRX 依目標序列化記錄，IDE 載入未實測。\\n")''')

open(path, "w", encoding="utf-8").write(src)
print("part3 ok")
