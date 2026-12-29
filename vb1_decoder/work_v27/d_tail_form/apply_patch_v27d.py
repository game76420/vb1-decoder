#!/usr/bin/env python3
"""v27D patch 套用：apply_patch_v27d.py <pkg_dir>（原地改 vb1_decoder.py/vb1_gui.py）。
Tier B 長尾定案 + 表單證據欄。只靜態證據，見 report.md。"""
import os, sys
pkg = sys.argv[1]
def edit(fname, pairs):
    p = os.path.join(pkg, fname)
    s = open(p, encoding="utf-8").read()
    for old, new in pairs:
        assert s.count(old) == 1, (fname, old[:80], s.count(old))
        s = s.replace(old, new)
    open(p, "w", encoding="utf-8").write(s)
    print(fname, "edits", len(pairs))

DEC = [
# --- 1. ON_ERROR_GUESS -> ERR_HANDLER_POP（VB2 1FC6 / VB3 1FE2）---
# handler: cmp sp,錯誤鏈; pop 鏈; pop si; si 偶 lods 下一 token。
# 語境: 全在有 ON_ERROR_GOTO 的程序, 處理標籤前/程序尾前。
("""    0x1FC6: 'ON_ERROR_GUESS',""",
 """    0x1FC6: 'ERR_HANDLER_POP',  # v27D 錯誤鏈 pop（處理標籤前/程序尾清理）"""),
("""    0x1FE2: ('BRANCH', 'ON_ERROR_GUESS（第二十輪A 手動定案 Tier B：錯誤鏈操作推定）'),""",
 """    0x1FE2: ('BRANCH', 'ERR_HANDLER_POP（v27D handler pop 錯誤鏈+si，處理標籤前/程序尾清理）'),"""),
# --- 2. LOAD_DESC_OBJECT_GUESS -> LOAD_ARRAY_ELEM_OBJECT（VB3 4DEA）---
("""    0x4DEA: ('LOAD', 'LOAD_DESC_OBJECT_GUESS（物件描述子載入推定 Tier B）'),""",
 """    0x4DEA: ('LOAD', 'LOAD_ARRAY_ELEM_OBJECT（v27D operand=[dim,desc]，handler call 元素位址後 push far 物件）'),"""),
# --- 3. AL6F -> PRINT_ITEM_COMMA（VB2 5466 / VB3 614D）---
("""    0x5466: 'RUNTIME_STMT_AL6F_GUESS',  # stmt 6 al 分派 runtime 敘述（Print/Cls 族）""",
 """    0x5466: 'PRINT_ITEM_COMMA',  # v27D al=0x6f Print 項目逗號形（非末項）"""),
("""    0x614D: ('RUNTIME', 'RUNTIME_STMT_AL6F_GUESS（第二十輪A 模板推定 Tier B：al 分派 runtime 敘述（Print/Cls 族））'),""",
 """    0x614D: ('RUNTIME', 'PRINT_ITEM_COMMA（v27D al=0x6f Print 項目逗號形，非末項）'),"""),
# --- 4. VB2 53F7 al70 -> PRINT_ITEM_VARIANT_B（同 VB3 60DE）---
("""    0x53F7: 'PRINT_DISPATCH_GUESS',  # stmt 10 Print 分派表""",
 """    0x53F7: 'PRINT_ITEM_VARIANT_B',  # v27D al=0x70 Print Variant 項目（同 VB3 60DE）"""),
# --- 5. VB2 1055 -> COERCE_VARIANT_CURRENCY（tag 表分派）---
("""    0x1055: 'PRINT_DISPATCH_GUESS',""",
 """    0x1055: 'COERCE_VARIANT_CURRENCY',  # v27D pop tag jmp cs:10d2 表，Variant->Currency"""),
# --- 6. VARIANT_LOAD_7570 -> LOAD_RECORD_VARIANT ---
("""    0x7570: ('EXPR', 'VARIANT_LOAD_7570_GUESS（lods operand，Tier B）'),""",
 """    0x7570: ('EXPR', 'LOAD_RECORD_VARIANT（v27D add sp,4 pop far 位址，operand=記錄大小，push 0/size/tag3）'),"""),
# --- 7. LODS_OP VB3 4FA6 -> LOCAL_RELEASE ---
# (token 表中以模板行存在，見下方 step 前的語意覆寫追加)
# --- step: ERR_HANDLER_POP / LOCAL_RELEASE / LOAD_RECORD_VARIANT /
#     COERCE_VARIANT_CURRENCY identity ---
("""        elif m == "ERR_HANDLER_MARK":
            stats["err_handler_mark"] += 1""",
 """        elif m == "ERR_HANDLER_MARK":
            stats["err_handler_mark"] += 1
        elif m == "ERR_HANDLER_POP":
            # v27D: 編譯器生成錯誤鏈 pop（處理標籤前/程序尾），
            # 無源碼敘述對應，同 PROC_CLEANUP 清理類 identity。
            stats["err_handler_pop"] += 1
            stmt_notes.append("錯誤處理鏈 pop（編譯器生成清理）")
        elif m == "LOCAL_RELEASE":
            # v27D: operand=bp 相對偏移，釋放本機物件/字串槽
            # （handler les [bp+di] 清槽 dispatch id20 釋放）。
            stats["local_release"] += 1
        elif m == "LOAD_RECORD_VARIANT":
            # v27D: far 位址在堆疊頂（寬2），換成記錄 Variant（寬3），
            # 運算式身分維持位址運算式（同 COERCE identity 慣例）。
            if widths:
                widths[-1] = 3
            stats["load_record_variant"] += 1
        elif m == "COERCE_VARIANT_CURRENCY":
            if widths:
                widths[-1] = 4
            stats["coerce_variant_currency"] += 1
        elif m == "LOAD_ARRAY_ELEM_OBJECT":
            # v27D: operand=[dim,desc]，索引在堆疊，push far 物件。
            _dim = ops[0] if ops and 1 <= ops[0] <= 4 else 1
            _idx = [pop("array_elem_object_idx") for _ in range(_dim)]
            push(f"{desc_expr(m, ops[1] if len(ops) > 1 else None)}"
                 f"({', '.join(reversed(_idx))})", 2)
            stats["load_array_elem_object"] += 1
        elif m == "PRINT_ITEM_COMMA":
            # v27D: Print 項目逗號分隔（非末項），frame 保留供後續項目。
            _item = pop("print_item_comma")
            if gfx is None:
                gfx = {"obj": "?", "coords": []}
                reasons["explicit:GRAPHICS_FRAME_NO_OBJ"] += 1
            stats["print_stmt"] += 1
            return f"{gfx['obj']}.Print {_item}," """),
# --- step: Print frame 保留至 PRINT_NEWLINE（項目不清 frame）---
("""            obj = gfx["obj"]
            if not m.endswith("_SEMI"):
                gfx = None
            stats["print_stmt"] += 1
            return f"{obj}.Print {item}\"""",
 """            obj = gfx["obj"]
            # v27D: Print 項目不清 frame——分號/逗號多項目共用
            # 同一 frame，PRINT_NEWLINE 或下一 frame 開啟才結束。
            # 舊版非 SEMI 項目清 frame 致後續項目 ?.Print。
            stats["print_stmt"] += 1
            return f"{obj}.Print {item}\""""),
("""            obj = gfx["obj"]
            gfx = None
            stats["print_stmt"] += 1
            return f"{obj}.Print {item}\"""",
 """            obj = gfx["obj"]
            # v27D: 同上，項目不清 frame（PRINT_NEWLINE 結束）。
            stats["print_stmt"] += 1
            return f"{obj}.Print {item}\""""),
# --- CASE_RANGE 運算式界限建模 ---
("""            _bound_ok = lambda _v: _v not in ("?", "frame_space") and \\
                not re.search(r" (?:And|Or|<=|>=|<>) ", _v)
            if _bound_ok(lo_v) and _bound_ok(hi_v) and \\
                    (re.fullmatch(_lit, lo_v) or
                     re.fullmatch(_lit, hi_v)):
                val = stack[-1] if stack and not re.fullmatch(
                    _lit, stack[-1]) and stack[-1] != "?" \\
                    else "select_expr\"""",
 """            _bound_ok = lambda _v: _v not in ("?", "frame_space") and \\
                not re.search(r" (?:And|Or|<=|>=|<>) ", _v) and \\
                "?" not in _v
            # v27D: 界限皆運算式（如 Case x+10 To x+11）同 handler
            # pop hi/lo 模型建模，條件為 Select 值在下層且非字面；
            # 界限含 And/Or/比較或 ? 仍未建模明標。
            _val_ok = bool(stack) and not re.fullmatch(
                _lit, stack[-1]) and stack[-1] not in ("?", "frame_space")
            if _bound_ok(lo_v) and _bound_ok(hi_v) and \\
                    (re.fullmatch(_lit, lo_v) or
                     re.fullmatch(_lit, hi_v) or _val_ok):
                val = stack[-1] if _val_ok else "select_expr\""""),
]
edit("vb1_decoder.py", DEC)

# 4FA6 語意覆寫追加在 v26E 區塊後（VB3_SEMANTICS.update 錨點）
p = os.path.join(pkg, "vb1_decoder.py")
s = open(p, encoding="utf-8").read()
anchor = """VB3_SEMANTICS.update({
    0x3654: ('STORE', 'ASSIGN_REF_MODE4（id100 helper=7958 ret=none prefix=[26 ad 83 f8 ff 74 01 50]）'),
})"""
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + """
# --- 第二十七輪 D（work_v27/d_tail_form）：Tier B 長尾定案 ---
# 0x4FA6 LOCAL_RELEASE：lods operand(bp 相對偏移)；cmp [bp+di+2],0；
# les bx,[bp+di] 清槽；ax=0x14 dispatch 釋放。語境程序尾清理串。
VB3_SEMANTICS.update({
    0x4FA6: ('RUNTIME', 'LOCAL_RELEASE（v27D 本機物件/字串槽釋放，operand=bp 偏移）'),
})""")
open(p, "w", encoding="utf-8").write(s)
print("vb1_decoder.py v27D override ok")

# --- batch2 ---
DEC2 = [
("""    0x0523: 'LOAD_ARRAY_STRING_GUESS',
    0x0543: 'LOAD_ARRAY_STRING_GUESS',""",
 """    0x0523: 'LOAD_ARRAY_STRING',  # v27D handler 元素位址+字串 load
    0x0543: 'LOAD_ARRAY_STRING',"""),
("""    0x3A0C: 'DISPATCH_150_GUESS',""",
 """    0x3A0C: 'FPOW_SINGLE',  # v27D fxch+dispatch id150 冪運算"""),
("""    0x6807: 'DISPATCH_13_GUESS',""",
 """    0x6807: 'INSTR_FN_4ARG',  # v27D dispatch id13 InStr 四引數形"""),
("""    0x22F8: 'GRAPHICS_COORD_GUESS',""",
 """    0x22F8: 'GRAPHICS_COORD_32_H',  # v27D di=0x32 座標對槽"""),
("""    0x050E: ('LOAD', 'LOAD_ARRAY_STRING_GUESS（第二十輪A 陣列元素尾形 Tier B：dispatch id18 字串元素 load 推定）'),
    0x051E: ('LOAD', 'LOAD_ARRAY_STRING_GUESS（第二十輪A 陣列元素尾形 Tier B：dispatch id18 字串元素 load 推定）'),
    0x0520: ('LOAD', 'LOAD_ARRAY_STRING_GUESS（第二十輪A 陣列元素尾形 Tier B：dispatch id18 字串元素 load 推定）'),
    0x0523: ('LOAD', 'LOAD_ARRAY_STRING_GUESS（第二十輪A 陣列元素尾形 Tier B：dispatch id18 字串元素 load 推定）'),""",
 """    0x050E: ('LOAD', 'LOAD_ARRAY_STRING（v27D 陣列字串元素 load，handler 元素位址+dispatch 字串）'),
    0x051E: ('LOAD', 'LOAD_ARRAY_STRING（v27D 同上）'),
    0x0520: ('LOAD', 'LOAD_ARRAY_STRING（v27D 同上）'),
    0x0523: ('LOAD', 'LOAD_ARRAY_STRING（v27D 同上）'),"""),
("""    0x3B4E: ('RUNTIME', 'VARIANT_OP_GUESS（第二十輪A 模板推定 Tier B：Variant 運算表入口（and/or/xor 族））'),""",
 """    0x3B4E: ('RUNTIME', 'CASE_TEST_VARIANT_EQ（v27D ax=a6 Variant 比較 je push -1/0，Select 測試）'),"""),
("""    0x5170: ('RUNTIME', 'FPU_CMP_GUESS（第二十輪A 模板推定 Tier B：FPU 比較/入口）'),""",
 """    0x5170: ('RUNTIME', 'ARG_FRAME_STORE_B（v27D tag 表分派引數框存入，call 5204）'),"""),
("""    0x6045: ('RUNTIME', 'RUNTIME_STMT_AL75_GUESS（第二十輪A 模板推定 Tier B：al 分派 runtime 敘述（Print/Cls 族））'),""",
 """    0x6045: ('RUNTIME', 'PRINT_ITEM_INT_SEMI（v27D al=0x75 Print 整數項目分號形）'),"""),
("""    0x4255: ('RUNTIME', 'DISPATCH_150_GUESS（第二十輪A dispatch未定案 Tier B：dispatch id150 身分未證）'),""",
 """    0x4255: ('RUNTIME', 'VARIANT_POW（v27D Variant 冪運算 dispatch id150）'),"""),
("""    0x3B92: ('EXPR', 'DISPATCH_150_GUESS（id150 helper=7958 ret=none prefix=[9b d9 c9]）'),  # stmt 17""",
 """    0x3B92: ('EXPR', 'FPOW_SINGLE（v27D fxch+dispatch id150 冪運算）'),  # stmt 17"""),
# step branches
("""        elif m == "PRINT_ITEM_COMMA":""",
 """        elif m == "LOAD_ARRAY_STRING":
            _dim = ops[0] if ops and ops[0] <= 8 else 1
            _idx = [pop("array_idx") for _ in range(_dim)]
            push(f"{desc_expr('ARRAY', ops[1] if len(ops) > 1 else None)}"
                 f"({', '.join(reversed(_idx))})", 2)
            stats["load_array_string"] += 1
        elif m == "INSTR_FN_4ARG":
            _cmp = pop("instr4"); _sub = pop("instr4")
            _src = pop("instr4"); _start = pop("instr4")
            push(f"InStr({_start}, {_src}, {_sub}, {_cmp})")
            stats["instr_fn_4arg"] += 1
        elif m in ("FPOW_SINGLE", "VARIANT_POW"):
            _exp = pop("pow"); _base = pop("pow")
            push(f"({_base} ^ {_exp})", 2 if m == "FPOW_SINGLE" else 3)
            stats["pow_op"] += 1
        elif m == "PRINT_ITEM_INT_SEMI":
            _item = pop("print_item_int_semi")
            if gfx is None:
                gfx = {"obj": "?", "coords": []}
                reasons["explicit:GRAPHICS_FRAME_NO_OBJ"] += 1
            stats["print_stmt"] += 1
            return f"{gfx['obj']}.Print {_item};"
        elif m == "PRINT_ITEM_COMMA":"""),
("""        elif m == "CMP_VARIANT_TEST":""",
 """        elif m in ("CMP_VARIANT_TEST", "CASE_TEST_VARIANT_EQ"):"""),
("""_VB23_GRAPHICS_COORD.update({"GRAPHICS_COORD_32_F", "GRAPHICS_COORD_32_G"})  # di=0x32 座標對槽""",
 """_VB23_GRAPHICS_COORD.update({"GRAPHICS_COORD_32_F", "GRAPHICS_COORD_32_G",
                             "GRAPHICS_COORD_32_H"})  # di=0x32 座標對槽"""),
]
edit("vb1_decoder.py", DEC2)

# --- batch3 表單：menu 下拉狀態證實子帶 + z 祖先後代證實子帶（共用段兩檔同步）---
FORM = [
# menu: level>=1 caption已存 + 四狀態 conf 證實/預設證實 => 狀態證實
# （chrome 度量/字型仍近似, 與 level0 同名 state_proven 口徑;
#   保守口徑由量測鏡像排除本子帶並列, 不擇高）
("""        _c["menu_evidence"] = {
            "confidence": "證實" if _bar else "推定",
            "basis_band": ("menu_bar_level0_state_proven" if _bar
                           else "menu_dropdown_hierarchy_inferred"),
            "basis": ("選單列 caption/Visible/Enabled 證實且繪於"
                      "選單列（第二十六輪 C）" if _bar else
                      "階層 pop 演算法/chrome 近似推定")}""",
 """        _drop = bool((_c.get("menu_level") or 0) >= 1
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
                      "階層 pop 演算法/chrome 近似推定")}"""),
# z: 重疊對象全為祖先/後代 => 父子視窗疊放由容器樹決定
("""    _clean_drawn = [c for c in controls if _clean(c)]""",
 """    _clean_drawn = [c for c in controls if _clean(c)]
    # 第二十七輪 D：祖先鏈（parent_pos 上溯）。與 clean 集重疊
    # 對象全為祖先/後代者，疊放由容器樹（子視窗恆在父面
    # 之上）決定，z 序不影響繪製結果，計證實子帶
    # ancestor_descendant_z_proven；含同層/跨樹重疊者維持推定。
    _anc = []
    for _i, _c in enumerate(controls):
        _s = set()
        _p = _c.get("parent_pos")
        _seen = 0
        while _p is not None and 0 <= _p < len(controls) \\
                and _seen < 64:
            _s.add(_p)
            _p = controls[_p].get("parent_pos")
            _seen += 1
        _anc.append(_s)
    _pos_of = {id(_c): _i for _i, _c in enumerate(controls)}"""),
("""        _overlap_clean = 0
        if geom and _clean(ctl):
            for other in _clean_drawn:
                if other is ctl:
                    continue
                og = other.get("geometry_abs") or other["geometry"]
                if min(geom[0] + geom[2], og[0] + og[2]) > \\
                        max(geom[0], og[0]) and \\
                        min(geom[1] + geom[3], og[1] + og[3]) > \\
                        max(geom[1], og[1]):
                    _overlap_clean += 1
        _z_proven = bool(geom and _clean(ctl)
                         and _overlap_clean == 0)""",
 """        _overlap_clean = 0
        _ovl_others = []
        if geom and _clean(ctl):
            for other in _clean_drawn:
                if other is ctl:
                    continue
                og = other.get("geometry_abs") or other["geometry"]
                if min(geom[0] + geom[2], og[0] + og[2]) > \\
                        max(geom[0], og[0]) and \\
                        min(geom[1] + geom[3], og[1] + og[3]) > \\
                        max(geom[1], og[1]):
                    _overlap_clean += 1
                    _ovl_others.append(other)
        _z_no_overlap = bool(geom and _clean(ctl)
                             and _overlap_clean == 0)
        _z_ancestor = bool(
            geom and _clean(ctl) and _overlap_clean > 0
            and all(_pos_of[id(_o)] in _anc[pos]
                    or pos in _anc[_pos_of[id(_o)]]
                    for _o in _ovl_others))
        _z_proven = _z_no_overlap or _z_ancestor"""),
("""            "basis_band": ("no_overlap_z_irrelevant" if _z_proven
                           else "record_order_inferred"),
            "basis": ("與 clean 繪製集無重疊，z-order 對繪製"
                      "結果無效應（第二十六輪 C）" if _z_proven
                      else "記錄序=繪製序（無顯式 z 欄位；容器樹"
                      "深度優先序列化，同層序/父子序有結構證據）"),""",
 """            "basis_band": ("no_overlap_z_irrelevant"
                           if _z_no_overlap
                           else "ancestor_descendant_z_proven"
                           if _z_ancestor
                           else "record_order_inferred"),
            "basis": ("與 clean 繪製集無重疊，z-order 對繪製"
                      "結果無效應（第二十六輪 C）" if _z_no_overlap
                      else "重疊對象全為祖先/後代，子視窗恆在"
                      "父面之上，疊放由容器樹深度優先序列化"
                      "決定（第二十七輪 D）"
                      if _z_ancestor
                      else "記錄序=繪製序（無顯式 z 欄位；容器樹"
                      "深度優先序列化，同層序/父子序有結構證據）"),"""),
]
edit("vb1_decoder.py", FORM)
edit("vb1_gui.py", FORM)

# --- batch3 GUI：控制項 caption mnemonic 底線（選單 v26C 已有,
# 控制項舊版刪 & 不畫底線; && 字面 & 一併修正）---
GUI3 = [
("""        caption = (ctl.get("caption") or "").replace("&", "")
        # 乾淨模式 caption 缺失畫空白（runtime 真值），不拿名稱冒充
        label = caption if clean else (caption or ctl["name"])""",
 """        _cap_raw = ctl.get("caption") or ""
        # 第二十七輪 D：控制項 mnemonic（&X 底線、&& 字面 &），
        # 舊版一律刪 & 不畫底線（選單第二十六輪 C 已修正）。
        caption, _mn_under = self._mnemonic(_cap_raw)
        # 乾淨模式 caption 缺失畫空白（runtime 真值），不拿名稱冒充
        label = caption if clean else (caption or ctl["name"])
        if label != caption:
            _mn_under = None"""),
("""            canvas.create_text(
                (x0 + x1) / 2, (y0 + y1) / 2,
                text=self._clip_single(label, font, x1 - x0 - 6),
                font=font, fill=fore, tags=tag)
        elif cls == "Line" and ctl.get("line_points"):""",
 """            _btxt = self._clip_single(label, font, x1 - x0 - 6)
            canvas.create_text(
                (x0 + x1) / 2, (y0 + y1) / 2,
                text=_btxt,
                font=font, fill=fore, tags=tag,
                underline=_mn_under if (_mn_under is not None
                                        and _mn_under < len(_btxt))
                else -1)
        elif cls == "Line" and ctl.get("line_points"):"""),
("""            canvas.create_text(x0 + 9, y0 + _fh, anchor="w",
                               text=self._clip_single(
                                   label, font, x1 - x0 - 16),
                               font=font, fill=fore, tags=tag)""",
 """            _ftxt = self._clip_single(label, font, x1 - x0 - 16)
            canvas.create_text(x0 + 9, y0 + _fh, anchor="w",
                               text=_ftxt,
                               font=font, fill=fore, tags=tag,
                               underline=_mn_under
                               if (_mn_under is not None
                                   and _mn_under < len(_ftxt))
                               else -1)"""),
("""            canvas.create_text(
                (x0 if _al == 1 else x0 + box + 4), (y0 + y1) / 2,
                anchor="w",
                text=self._clip_single(label, font,
                                       x1 - x0 - box - 6),
                font=font, fill=fore, tags=tag)""",
 """            _ctxt = self._clip_single(label, font,
                                      x1 - x0 - box - 6)
            canvas.create_text(
                (x0 if _al == 1 else x0 + box + 4), (y0 + y1) / 2,
                anchor="w",
                text=_ctxt,
                font=font, fill=fore, tags=tag,
                underline=_mn_under if (_mn_under is not None
                                        and _mn_under < len(_ctxt))
                else -1)"""),
]
edit("vb1_gui.py", GUI3)
