#!/usr/bin/env python3
"""v28D patch 套用：apply_patch_v28d.py <pkg_dir>（原地改 vb1_decoder.py/vb1_gui.py）。
Tier B 長尾定案 + 表單證據欄。只靜態證據，見 report.md。"""
import os, sys
pkg = sys.argv[1]
def edit(fname, pairs):
    p = os.path.join(pkg, fname)
    s = open(p, encoding="utf-8").read()
    for old, new in pairs:
        assert s.count(old) == 1, (fname, old[:90], s.count(old))
        s = s.replace(old, new)
    open(p, "w", encoding="utf-8").write(s)
    print(fname, "edits", len(pairs))

# ---------- Tier B 長尾：token 定案（覆寫表追加）----------
p = os.path.join(pkg, "vb1_decoder.py")
s = open(p, encoding="utf-8").read()
anchor = """VB3_SEMANTICS.update({
    0x6C10: ('LOAD', 'LOAD_FIELD_CURRENCY（pop base push [bx+6..0] 8B Currency 欄位）'),"""
assert s.count(anchor) == 1
# 在 v27E 區塊前插入 v28D 區塊（覆寫優先序：後者勝，v27E 不衝突）
v28_block = '''# --- 第二十八輪 D（work_v28/d_tail_form）：Tier B 長尾定案 ---
# handler 靜態反組譯 + 語境雙證據，見 work_v28/d_tail_form/report.md。
# FILECOPY_STMT dispatch id87：stub call helper id byte 0x56，
# 鄰 Dir id86/FileDateTime id88；語境雙字串引數（CtDiskCopy
# 31 例 farref 對、BioBase FileCopy global,"BACKUP.SDB" 與
# FileCopy "REPAIR.SDB",global），Name As 為 id106 另有定案。
# RESET_STMT id128：無引數，語境恆在 Close/Close #n 後或程序首
# （FontMonster 21 例）；SEEK_STMT id129：檔案號+Long 位置
# （MeasurePleasure Seek #1,5633、FontMonster Seek #global,var）。
# FILE_INPUT_VAR_D id134：FILE_INPUT_SETUP..END 間 farref 目標
# （MultiLabel Input #1,var 5 例，同 id123/124/127 家族）。
# OBJECT_TEMP_RELEASE kind ax=0xb..0x17 入口共尾 0x7a53：
# 堆疊 far 物件 vtable+0x10 Release、清槽，編譯器暫存清理，
# 語境恆在方法呼叫/LoadPicture 後 LOAD_DESC_FARREF 尾。
# PRINT_SPC al=0x61（同 VB2 0x5451 定案，al62=Tab 前一碼）。
# IF_FALSE_LONG_B：pop ax/dx,or,jne 跳過標籤字，假則 si=標籤
# （同 VB1 IF_FALSE_LONG 本體；Hurri101 And Long 後分支）。
# COERCE_VARIANT_SINGLE 0x1039：pop tag jmp cs:10ae 表，
# 語境 Variant 後接 Single 比較/PUSH_TYPE_8004 設定。
VB2_LABELS.update({
    0x50D7: 'FILECOPY_STMT', 0x35C3: 'RESET_STMT',
    0x35C9: 'SEEK_STMT', 0x351E: 'FILE_INPUT_VAR_D',
    0x3359: 'IF_FALSE_LONG_B', 0x335C: 'IF_FALSE_LONG_B',
    0x335F: 'IF_FALSE_LONG_B',
    # 69F0 pop ax 入 Mid$ 本體（69E7 xor ax 同尾，VB3 773A 對應）
    0x69F0: 'MID_ASSIGN_STMT',
    # Print al 族：6C 整數項目/71 Variant 項目（語境恆 Print
    # frame 內消費堆疊頂項目，分隔符形未定案，渲染不加分隔符）
    0x534B: 'PRINT_ITEM_INT_B', 0x53A8: 'PRINT_ITEM_VARIANT_C',
    # id130 恆在 Print # 設定序（檔案號/TYPE_DESC_86/
    # FILE_PRINT_SETUP）之前，continuation 無堆疊效果
    0x54AC: 'PRINT_FILE_MODE',
    0x3518: 'FILE_INPUT_VAR_B',   # id124 同 VB3 369E
    0x3493: 'INPUT_STRING_FN',    # id92 Input$(count,#file)
    0x532B: 'PRINT_ITEM_VARIANT_D',
    0x104B: 'COERCE_VARIANT_SINGLE',
})
VB3_SEMANTICS.update({
    0x53D7: ('CALL', 'FILECOPY_STMT（v28D dispatch id87 FileCopy 雙字串引數）'),
    0x3749: ('CALL', 'RESET_STMT（v28D dispatch id128 Reset，無引數）'),
    0x374F: ('CALL', 'SEEK_STMT（v28D dispatch id129 Seek #檔案號,位置）'),
    0x36A4: ('CALL', 'FILE_INPUT_VAR_D（v28D dispatch id134 Input # 變數）'),
    0x6138: ('CALL', 'PRINT_SPC（v28D al=0x61 Spc(n)，同 VB2 5451）'),
    0x34E5: ('BRANCH', 'IF_FALSE_LONG_B（v28D pop ax/dx or jne，Long 假跳標籤）'),
    0x1039: ('COERCE', 'COERCE_VARIANT_SINGLE（v28D pop tag jmp cs:10ae，Variant->Single）'),
    0x7731: ('RUNTIME', 'MID_ASSIGN_STMT（v28D xor ax 同尾 773b，Mid$ 指派）'),
    0x6032: ('CALL', 'PRINT_ITEM_INT_B（v28D al=0x6c Print 整數項目，分隔符形未定案）'),
    0x6039: ('CALL', 'PRINT_ITEM_LONG_B（v28D al=0x6d Print Long 項目，分隔符形未定案）'),
    0x608F: ('CALL', 'PRINT_ITEM_VARIANT_C（v28D al=0x71 Print Variant 項目）'),
    0x6193: ('CALL', 'PRINT_FILE_MODE（v28D dispatch id130 Print # 模式設定，identity）'),
    0x53C6: ('EXPR', 'DIR_FN_B（v28D dispatch id85 Dir$ 無引數形，同 VB2 50C6）'),
    0x603F: ('CALL', 'PRINT_ITEM_CURRENCY（v28D al=0x87 Print Currency 項目）'),
    0x3708: ('CALL', 'FILE_INPUT_VAR_E（v28D dispatch id103 Input # 陣列元素變數）'),
    0x7A0A: ('RUNTIME', 'OBJECT_TEMP_RELEASE（v28D kind0xb vtable+10 Release 暫存物件清理）'),
    0x7A11: ('RUNTIME', 'OBJECT_TEMP_RELEASE（v28D kind0xc vtable+10 Release）'),
    0x7A18: ('RUNTIME', 'OBJECT_TEMP_RELEASE（v28D kind0xd vtable+10 Release）'),
    0x7A1F: ('RUNTIME', 'OBJECT_TEMP_RELEASE（v28D kind0xe vtable+10 Release）'),
    0x7A26: ('RUNTIME', 'OBJECT_TEMP_RELEASE（v28D kind0xf vtable+10 Release）'),
    0x7A2D: ('RUNTIME', 'OBJECT_TEMP_RELEASE（v28D kind0x10 vtable+10 Release）'),
    0x7A34: ('RUNTIME', 'OBJECT_TEMP_RELEASE（v28D kind0x11 vtable+10 Release）'),
    0x7A3B: ('RUNTIME', 'OBJECT_TEMP_RELEASE（v28D kind0x12 vtable+10 Release）'),
    0x7A42: ('RUNTIME', 'OBJECT_TEMP_RELEASE（v28D kind0x15 vtable+10 Release）'),
    0x7A49: ('RUNTIME', 'OBJECT_TEMP_RELEASE（v28D kind0x16 vtable+10 Release）'),
    0x7A50: ('RUNTIME', 'OBJECT_TEMP_RELEASE（v28D kind0x17 vtable+10 Release）'),
})

'''
s = s.replace(anchor, v28_block + anchor)
open(p, "w", encoding="utf-8").write(s)
print("vb1_decoder.py v28D token block ok")

DEC = [
# step: FILECOPY/RESET/SEEK/OBJECT_TEMP_RELEASE（接 NAME_STMT 後）
("""        elif m == "NAME_STMT":
            _new, _old = pop("name_new"), pop("name_old")
            return f"Name {_old} As {_new}\"""",
 """        elif m == "NAME_STMT":
            _new, _old = pop("name_new"), pop("name_old")
            return f"Name {_old} As {_new}"
        elif m == "FILECOPY_STMT":
            # v28D: dispatch id87，堆疊 [source, destination]
            _dst, _src = pop("filecopy_dst"), pop("filecopy_src")
            stats["filecopy_stmt"] += 1
            return f"FileCopy {_src}, {_dst}"
        elif m == "INPUT_STRING_FN":
            _fno, _cnt = pop("input_string_file"), pop("input_string_count")
            stats["input_string_fn"] += 1
            push(f"Input$({_cnt}, #{_fno})", 2)
        elif m == "RESET_STMT":
            stats["reset_stmt"] += 1
            return "Reset"
        elif m == "SEEK_STMT":
            _pos, _fno = pop("seek_pos"), pop("seek_file")
            stats["seek_stmt"] += 1
            return f"Seek #{_fno}, {_pos}"
        elif m == "OBJECT_TEMP_RELEASE":
            # v28D: 編譯器暫存物件 Release（vtable+0x10、清槽），
            # 消費 LOAD_DESC_FARREF 推入的 far 參照，無源碼敘述。
            pop("object_temp_release")
            stats["object_temp_release"] += 1"""),
# FILE_INPUT_VAR_D 入既有分支
("""        elif m in ("FILE_INPUT_VAR", "FILE_INPUT_VAR_B", "FILE_INPUT_VAR_C"):  # v27-E id124 同堆疊效果""",
 """        elif m in ("FILE_INPUT_VAR", "FILE_INPUT_VAR_B", "FILE_INPUT_VAR_C",
                   "FILE_INPUT_VAR_D", "FILE_INPUT_VAR_E"):  # v27-E/v28D 同堆疊效果"""),
# COERCE_VARIANT_SINGLE 寬度：SINGLE 含 INT 子字串，排除誤判寬1
("""            if widths:
                widths[-1] = 1 if ("INT" in m and "LONG" not in m
                                   and "STRING" not in m) else 2""",
 """            if widths:
                # v28D: SINGLE 含 INT 子字串，須排除（寬2）
                widths[-1] = 1 if ("INT" in m and "LONG" not in m
                                   and "STRING" not in m
                                   and "SINGLE" not in m) else 2"""),
# GFX 巢狀 frame：coords 已有或 Print frame 時堆疊外層，
# TextWidth/Line/PSet/Circle closer 後還原（MultiLabel
# Line (obj.TextWidth(..), obj.TextHeight(..)) 內層 frame
# 覆寫外層致 ?.Line 根因）
("""    gfx = None          # 圖形 frame 狀態 {obj, coords:[(x,y)]}""",
 """    gfx = None          # 圖形 frame 狀態 {obj, coords:[(x,y)]}
    gfx_stack = []      # v28D 巢狀 frame 外層保存（TextWidth 內嵌）"""),
("""        if prev_partial:
            del stack[prev_depth:]
            del widths[prev_depth:]
            gfx = None""",
 """        if prev_partial:
            del stack[prev_depth:]
            del widths[prev_depth:]
            gfx = None
            gfx_stack = []"""),
("""        elif m in ("GFX_FRAME_OPEN", "VARIANT_FRAME_OP", "ARG_FRAME"):
            obj = pop("graphics_obj")
            gfx = {"obj": obj, "coords": []}
            stats["graphics_frame"] += 1""",
 """        elif m in ("GFX_FRAME_OPEN", "VARIANT_FRAME_OP", "ARG_FRAME"):
            obj = pop("graphics_obj")
            # v28D: 外層 frame 已有座標或為 Print frame 時保存，
            # 內層 TextWidth/TextHeight closer 後還原外層。
            if gfx is not None and (gfx.get("coords")
                                    or gfx.get("obj") == "print_file"
                                    or str(gfx.get("obj", ""))
                                    .startswith("#")):
                gfx_stack.append(gfx)
            gfx = {"obj": obj, "coords": []}
            stats["graphics_frame"] += 1"""),
("""            s = pop("text_measure")
            obj = (gfx or {}).get("obj", "?")
            gfx = None""",
 """            s = pop("text_measure")
            obj = (gfx or {}).get("obj", "?")
            gfx = gfx_stack.pop() if gfx_stack else None"""),
]
edit("vb1_decoder.py", DEC)

edit("vb1_decoder.py", [
    ('''        elif m in ("PRINT_ITEM", "PRINT_ITEM_SINGLE",
                   "PRINT_ITEM_DOUBLE"):''',
     '''        elif m in ("PRINT_ITEM", "PRINT_ITEM_SINGLE",
                   "PRINT_ITEM_DOUBLE", "PRINT_ITEM_INT_B",
                   "PRINT_ITEM_LONG_B", "PRINT_ITEM_VARIANT_C",
                   "PRINT_ITEM_VARIANT_D", "PRINT_ITEM_CURRENCY"):'''),
    ('''        elif m == "PRINT_SPC":''',
     '''        elif m == "PRINT_FILE_MODE":
            # v28D: Print # 模式設定（id130），無堆疊效果，
            # 後接檔案號/FILE_PRINT_SETUP 建立 frame。
            stats["print_file_mode"] += 1
        elif m == "PRINT_SPC":'''),
])

# LINE/PSET/CIRCLE closer 還原外層（gfx = None 三處同形，逐一以上下文編輯）
p = os.path.join(pkg, "vb1_decoder.py")
s = open(p, encoding="utf-8").read()
for old, new in [
    ("""            coords = ", ".join(f"({x}, {y})" for x, y in gfx["coords"])
            obj = gfx["obj"]
            gfx = None
            stats["graphics_stmt"] += 1
            box = " B" if ops and ops[0] else ""
            return f"{obj}.Line {coords}, {color}{box}\"""",
     """            coords = ", ".join(f"({x}, {y})" for x, y in gfx["coords"])
            obj = gfx["obj"]
            gfx = gfx_stack.pop() if gfx_stack else None
            stats["graphics_stmt"] += 1
            box = " B" if ops and ops[0] else ""
            return f"{obj}.Line {coords}, {color}{box}\""""),
    ("""            coords = ", ".join(f"({x}, {y})" for x, y in gfx["coords"])
            obj = gfx["obj"]
            gfx = None
            stats["pset_stmt"] += 1""",
     """            coords = ", ".join(f"({x}, {y})" for x, y in gfx["coords"])
            obj = gfx["obj"]
            gfx = gfx_stack.pop() if gfx_stack else None
            stats["pset_stmt"] += 1"""),
    ("""            extra = (gfx or {}).get("extra", [])
            gfx = None
            stats["circle_stmt"] += 1""",
     """            extra = (gfx or {}).get("extra", [])
            gfx = gfx_stack.pop() if gfx_stack else None
            stats["circle_stmt"] += 1"""),
]:
    assert s.count(old) == 1, old[:80]
    s = s.replace(old, new)
open(p, "w", encoding="utf-8").write(s)
print("vb1_decoder.py gfx stack closers ok")

# ---------- 表單證據（decoder/GUI 共用段同步）----------
MENU_OLD = """        _drop = bool((_c.get("menu_level") or 0) >= 1
                     and _cap_stored
                     and all(_m.get(_k) in ("證實", "預設證實")
                             for _k in ("visible_confidence",
                                        "enabled_confidence",
                                        "checked_confidence",
                                        "shortcut_confidence")))
        _c["menu_evidence"] = {
            "confidence": "證實" if (_bar or _drop) else "推定",
            "basis_band": ("menu_bar_level0_state_proven" if _bar
                           else "menu_dropdown_state_proven"
                           if _drop
                           else "menu_dropdown_hierarchy_inferred"),
            "basis": ("選單列 caption/Visible/Enabled 證實且繪於"
                      "選單列（第二十六輪 C）" if _bar else
                      "下拉項 caption 已存且 Visible/Enabled/"
                      "Checked/Shortcut 證實或預設證實，GUI "
                      "下拉繪製使用（第二十七輪 D；chrome 度量"
                      "仍近似）" if _drop else
                      "階層 pop 演算法/chrome 近似推定")}"""
MENU_NEW = """        _drop = bool((_c.get("menu_level") or 0) >= 1
                     and _cap_stored
                     and all(_m.get(_k) in ("證實", "預設證實")
                             for _k in ("visible_confidence",
                                        "enabled_confidence",
                                        "checked_confidence",
                                        "shortcut_confidence")))
        # 第二十八輪 D：分隔線（separator 旗標/caption '-' 已存，
        # 狀態證實，GUI 下拉繪分隔線）與隱藏選單列項
        # （Visible=False stored 證實，GUI 選單列不繪；下拉隱藏
        # 項 v27 已計證實，選單列原漏計）。
        _sep = bool((_c.get("menu_level") or 0) >= 1
                    and _m.get("separator")
                    and all(_m.get(_k) in ("證實", "預設證實")
                            for _k in ("visible_confidence",
                                       "enabled_confidence",
                                       "checked_confidence",
                                       "shortcut_confidence")))
        _hidden = bool((_c.get("menu_level") or 0) == 0
                       and _cap_stored
                       and _m.get("visible") is False
                       and _m.get("visible_confidence") in (
                           "證實", "預設證實")
                       and _m.get("enabled_confidence") in (
                           "證實", "預設證實"))
        _c["menu_evidence"] = {
            "confidence": "證實" if (_bar or _drop or _sep
                                     or _hidden) else "推定",
            "basis_band": ("menu_bar_level0_state_proven" if _bar
                           else "menu_dropdown_state_proven"
                           if _drop
                           else "menu_separator_state_proven"
                           if _sep
                           else "menu_hidden_bar_state_proven"
                           if _hidden
                           else "menu_dropdown_hierarchy_inferred"),
            "basis": ("選單列 caption/Visible/Enabled 證實且繪於"
                      "選單列（第二十六輪 C）" if _bar else
                      "下拉項 caption 已存且 Visible/Enabled/"
                      "Checked/Shortcut 證實或預設證實，GUI "
                      "下拉繪製使用（第二十七輪 D；chrome 度量"
                      "仍近似）" if _drop else
                      "分隔線旗標/caption '-' 已存且狀態證實，"
                      "GUI 下拉繪分隔線（第二十八輪 D）" if _sep
                      else "選單列 Visible=False stored 證實，"
                      "GUI 選單列不繪（第二十八輪 D）" if _hidden
                      else "階層 pop 演算法/chrome 近似推定")}"""

Z_OLD = """        _z_proven = _z_no_overlap or _z_ancestor"""
Z_NEW = """        # 第二十八輪 D：clean 預覽不繪者（本體/祖先 Visible=False
        # 證實、表單外停放且幾何證實）z 對繪製結果無效應；
        # clean 集原已排除其為重疊對象，本體原漏計推定。
        _own_inv = bool(app.get("visible") is False
                        and (app.get("confidence") or {}).get(
                            "visible") in ("證實", "預設證實"))
        _anc_inv = any(
            (controls[_a].get("appearance") or {}).get(
                "visible") is False
            and ((controls[_a].get("appearance") or {}).get(
                "confidence") or {}).get("visible") in (
                    "證實", "預設證實")
            for _a in _anc[pos])
        _outside = bool(ctl.get("outside_form_full")
                        and (ctl.get("geometry_evidence") or {}
                             ).get("confidence") == "證實")
        _z_notdrawn = bool(geom and (_own_inv or _anc_inv
                                     or _outside))
        _z_proven = _z_no_overlap or _z_ancestor or _z_notdrawn"""
Z_BAND_OLD = """            "basis_band": ("no_overlap_z_irrelevant"
                           if _z_no_overlap
                           else "ancestor_descendant_z_proven"
                           if _z_ancestor
                           else "record_order_inferred"),"""
Z_BAND_NEW = """            "basis_band": ("no_overlap_z_irrelevant"
                           if _z_no_overlap
                           else "ancestor_descendant_z_proven"
                           if _z_ancestor
                           else "not_drawn_z_irrelevant"
                           if _z_notdrawn
                           else "record_order_inferred"),"""
Z_BASIS_OLD = """                      "決定（第二十七輪 D）"
                      if _z_ancestor
                      else "記錄序=繪製序（無顯式 z 欄位；容器樹\""""
Z_BASIS_NEW = """                      "決定（第二十七輪 D）"
                      if _z_ancestor
                      else "clean 預覽不繪（Visible=False 證實/"
                      "祖先隱藏/表單外停放幾何證實），z 對繪製"
                      "結果無效應（第二十八輪 D）"
                      if _z_notdrawn
                      else "記錄序=繪製序（無顯式 z 欄位；容器樹\""""

FONT_FN = '''

def _fp_font_evidence(controls):
    """第二十八輪 D：字型證據（原地寫 ctl["font_evidence"]）。
    caption 類控制項 caption 空且證實（缺存空省略序列化或
    已存空字串）且無解析字型者，設計時預覽無字形，字型對
    繪製結果無效應，計證實子帶
    font_no_glyphs_empty_caption_proven（同 z no_overlap /
    picture mode_irrelevant 先例）；有字 caption 缺存字型
    維持推定（預設名/大小未定案，不灌分）。"""
    _cap_only = {"Label", "CommandButton", "CheckBox",
                 "OptionButton", "Frame", "VBX:SSCommand",
                 "VBX:SSPanel", "VBX:SSFrame", "VBX:SSCheck",
                 "VBX:SSOption", "VBX:MhThreed", "VBX:Label3D",
                 "VBX:Mh3dButn", "VBX:CGroupBox"}
    _stored_src = ("ff00", "ff00-ff-u16", "ff00-seq",
                   "vbx-prop11-seq", "vbx-prop15-seq",
                   "vbx-prop22-seq", "vbx-prop33-seq",
                   "vbx-prop0-seq")
    for _c in controls:
        _app = _c.get("appearance") or {}
        _cap_proven = bool(
            _c.get("caption") == ""
            and (_c.get("caption_confidence") in (
                     "證實", "預設證實")
                 or _c.get("caption_source") in _stored_src))
        _no_glyphs = bool(
            _c.get("class_name") in _cap_only
            and _c.get("geometry") and _cap_proven
            and not _app.get("font"))
        _c["font_evidence"] = {
            "confidence": "證實" if _no_glyphs else "推定",
            "basis_band": ("font_no_glyphs_empty_caption_proven"
                           if _no_glyphs
                           else "font_default_or_parsed_inferred"),
            "basis": ("caption 空且證實、無解析字型，設計時"
                      "預覽無字形，字型無效應（第二十八輪 D）"
                      if _no_glyphs else
                      "解析字型證實或缺存預設推定，見 appearance"
                      " font/font_default 分級")}
    return controls
'''

for fname in ("vb1_decoder.py", "vb1_gui.py"):
    edit(fname, [(MENU_OLD, MENU_NEW), (Z_OLD, Z_NEW),
                 (Z_BAND_OLD, Z_BAND_NEW), (Z_BASIS_OLD, Z_BASIS_NEW)])
    # font evidence 函數接在 _fp_zorder_evidence 後（以其 return 錨點）
    p = os.path.join(pkg, fname)
    s = open(p, encoding="utf-8").read()
    anchor = """                      "深度優先序列化，同層序/父子序有結構證據）"),
        }
    return controls
"""
    assert s.count(anchor) == 1, (fname, s.count(anchor))
    s = s.replace(anchor, anchor + FONT_FN)
    open(p, "w", encoding="utf-8").write(s)
    print(fname, "font evidence fn ok")

# 呼叫點：decoder 兩組裝 + GUI 兩組裝
edit("vb1_decoder.py", [
    ("""    _fp_menu_evidence(controls)  # 第二十六輪 C
    _fp_zorder_evidence(controls)
    head_pics""",
     """    _fp_menu_evidence(controls)  # 第二十六輪 C
    _fp_zorder_evidence(controls)
    _fp_font_evidence(controls)  # 第二十八輪 D
    head_pics"""),
    # 第二組裝舊 inline menu 證據（僅選單列）改共用函數同步
    ("""        # 第二十六輪 C：選單列 level0 證據子集（同 GUI 共用段）
        for _c in controls:
            _m = _c.get("menu") or {}
            if _m:
                _bar_proven = bool(
                    (_c.get("menu_level") or 0) == 0
                    and _c.get("caption_source") in (
                        "menu-ff03", "menu-array-03")
                    and _m.get("visible_confidence") in (
                        "證實", "預設證實")
                    and _m.get("enabled_confidence") in (
                        "證實", "預設證實"))
                _c["menu_evidence"] = {
                    "confidence": "證實" if _bar_proven else "推定",
                    "basis_band": ("menu_bar_level0_state_proven"
                                   if _bar_proven else
                                   "menu_dropdown_hierarchy_inferred")}""",
     """        # 第二十八輪 D：menu 證據改共用函數（原 inline 僅
        # 選單列，與 GUI/第一組裝不一致）
        _fp_menu_evidence(controls)"""),
    ("""        _fp_zorder_evidence(controls)  # 第十五輪 E
        form["geometry_evidence"]""",
     """        _fp_zorder_evidence(controls)  # 第十五輪 E
        _fp_font_evidence(controls)  # 第二十八輪 D
        form["geometry_evidence"]"""),
])
edit("vb1_gui.py", [
    ("""    _fp_menu_evidence(controls)  # 第二十六輪 C
    _fp_zorder_evidence(controls)
    head_pics""",
     """    _fp_menu_evidence(controls)  # 第二十六輪 C
    _fp_zorder_evidence(controls)
    _fp_font_evidence(controls)  # 第二十八輪 D
    head_pics"""),
    ("""        _fp_menu_evidence(controls)  # 第二十六輪 C
        _fp_zorder_evidence(controls)  # 第十五輪 E：z-order 證據""",
     """        _fp_menu_evidence(controls)  # 第二十六輪 C
        _fp_zorder_evidence(controls)  # 第十五輪 E：z-order 證據
        _fp_font_evidence(controls)  # 第二十八輪 D"""),
])
print("apply_patch_v28d done")
