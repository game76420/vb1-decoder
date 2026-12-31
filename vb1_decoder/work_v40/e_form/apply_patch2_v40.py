#!/usr/bin/env python3
import io, os
HERE = os.path.dirname(os.path.abspath(__file__))

def edit(path, pairs):
    s = io.open(path, encoding="utf-8").read()
    for old, new in pairs:
        if s.count(old) != 1:
            raise SystemExit(f"{path}: count={s.count(old)} for {old[:90]!r}")
        s = s.replace(old, new)
    io.open(path, "w", encoding="utf-8").write(s)
    print("edited", path, len(pairs))

DEC = [
# VB4 font pid 普查更正
('''_VB4_FONT_PIDS = {"Form": {64}, "Label": {37}, "Frame": {25},
                  "CommandButton": {29}, "CheckBox": {27},
                  "OptionButton": {27}, "TextBox": {46},
                  "ComboBox": {42}, "ListBox": {42},
                  "PictureBox": {57}, "DriveListBox": {30},
                  "DirListBox": {31}, "FileListBox": {42}}''',
'''# v40E 更正（11 支普查 font 物件 dict 所在 pid）：Frame27
# （舊表 25 誤）、Option29（舊 27 誤）、Check32、List39、
# File41、Drive30；ComboBox 無已存 font 例，pid 未定不列
# （結構偵測仍可走）。舊表靠結構偵測整鏈走完、未假走。
_VB4_FONT_PIDS = {"Form": {64}, "Label": {37}, "Frame": {27},
                  "CommandButton": {29}, "CheckBox": {32},
                  "OptionButton": {29}, "TextBox": {46},
                  "ListBox": {39},
                  "PictureBox": {57}, "DriveListBox": {30},
                  "DirListBox": {31}, "FileListBox": {41}}'''),
# VB4 control appearance 衍生 + Line 正規化 + menu 富集
('''        menu = None
        if class_name == "Menu":
            # ff03 caption 後：07 ffff=有子選單、06 ffff=分隔線
            tail = props[2 + 2 + len(cap or "") + 1:] if cap else props
            menu = {"caption": cap,
                    "has_children": tail[:3] == b"\\x07\\xff\\xff",
                    "separator": cap == "-"}''',
'''        # v40E: VB4 appearance 衍生（顏色/邊框/Visible/字型
        # 等欄位供預覽繪製；pid 語意 VB3 propmap 同序推定
        # 整體降級，Font 物件形證實，見 _fp_appearance_
        # from_props tier_cap）
        if class_name and not class_name.startswith("未知"):
            _app = _fp_appearance_from_props(
                _parsed["props"], class_name,
                _parsed["parse_ok"], _parsed["error"],
                font_override=_parsed["font"], tier_cap="推定")
            _app["error"] = _parsed["error"]
        else:
            _app = {"props": {}, "parse_ok": False,
                    "error": "unknown-class"}
        # v40E: Line 端點正規化（同 VB1-3：geometry=
        # [minx,miny,|dx|,|dy|]、line_points 原端點證實；
        # 舊版 dx/dy 零/負使預覽 38 支 Line 全被丟棄）
        _line_points = None
        if class_name == "Line" and geom:
            _x1, _y1 = geom[0], geom[1]
            _x2, _y2 = geom[0] + geom[2], geom[1] + geom[3]
            _line_points = [_x1, _y1, _x2, _y2]
            geom = [min(_x1, _x2), min(_y1, _y2),
                    abs(geom[2]), abs(geom[3])]
        menu = None
        if class_name == "Menu":
            # ff03 caption 後：07 ffff=有子選單、06 ffff=分隔線
            tail = props[2 + 2 + len(cap or "") + 1:] if cap else props
            _mp = _parsed["props"]
            menu = {"caption": cap,
                    "has_children": bool(
                        tail[:3] == b"\\x07\\xff\\xff"
                        or _mp.get(7)),
                    "separator": cap == "-" or bool(_mp.get(6)),
                    # v40E: 選單狀態欄（pid2 Visible/4 Checked/
                    # 5 Enabled/8 Shortcut/11 WindowList/
                    # 12 HelpContextID，VB3 Menu 表同序推定）
                    "visible": bool(_mp[2]) if 2 in _mp else True,
                    "visible_confidence": (
                        "推定" if 2 in _mp else "預設推定"),
                    "enabled": bool(_mp[5]) if 5 in _mp else True,
                    "enabled_confidence": (
                        "推定" if 5 in _mp else "預設推定"),
                    "checked": bool(_mp.get(4)),
                    "checked_confidence": (
                        "推定" if 4 in _mp else "預設推定"),
                    "shortcut_code": _mp.get(8),
                    "shortcut": _fp_shortcut_name(_mp.get(8)),
                    "shortcut_confidence": (
                        "推定" if 8 in _mp else "預設推定"),
                    "caption_absent": cap is None,
                    "window_list": (bool(_mp[11])
                                    if 11 in _mp else None),
                    "help_context_id": _mp.get(12),
                    "unknown_tail": (None if _parsed["parse_ok"]
                                     else _parsed["error"])}'''),
('''            "geometry": geom,
            "geometry_source": "vb4-geom-pid（證實）" if geom else None,
            "geometry_evidence": None, "outside_form": False,
            "menu": menu, "vbx": _vbx,''',
'''            "geometry": geom,
            "geometry_source": "vb4-geom-pid（證實）" if geom else None,
            "geometry_evidence": (
                {"confidence": "證實", "kind": "vb4-geom-pid",
                 "basis": "VB4 屬性串流幾何 pid 循序解析"
                          "（第三十九輪 B）"}
                if geom else
                {"confidence": "未解", "kind": "vb4-geom-absent",
                 "basis": "幾何 pid 缺存，預設未定案"}),
            "outside_form": False,
            "line_points": _line_points,
            "menu": menu, "vbx": _vbx,'''),
('''            "pictures": pics, "picture_mode": None,
            "font": _parsed["font"], "font_detail": _parsed["font"],
            "appearance": {"props": {str(k): (list(v) if isinstance(v, tuple) else v) for k, v in _parsed["props"].items()},
                           "parse_ok": _parsed["parse_ok"],
                           "error": _parsed["error"]},''',
'''            "pictures": pics, "picture_mode": None,
            "font": _parsed["font"], "font_detail": _parsed["font"],
            "appearance": _app,'''),
# form appearance 衍生
('''    return {
        "name": name, "caption": caption,
        "caption_source": caption_source,
        "geometry": geometry, "geometry_evidence": None,
        "appearance": {"props": _form_props,
                       "parse_ok": _head_parsed["parse_ok"],
                       "error": _head_parsed["error"]},''',
'''    _form_app = _fp_appearance_from_props(
        _head_parsed["props"], "Form", _head_parsed["parse_ok"],
        _head_parsed["error"], font_override=_head_parsed["font"],
        tier_cap="推定")
    _form_app["error"] = _head_parsed["error"]
    return {
        "name": name, "caption": caption,
        "caption_source": caption_source,
        "geometry": geometry,
        "geometry_evidence": (
            {"confidence": "證實", "kind": "vb4-form-geom-pid",
             "basis": "VB4 表單 head 幾何 pid5 循序解析"}
            if geometry else None),
        "appearance": _form_app,'''),
]
edit(os.path.join(HERE, "pkg_after", "vb1_decoder.py"), DEC)

GUI = [
# VB4 preview branch 完整化
('''    if ver == 4:
        # 第三十八輪 F：VB4 表單在 segment 內，報告 forms 已含
        # 控制項名稱/類別/幾何/caption（證實值），直接組預覽。
        for form in report.get("forms") or []:
            controls = []
            for c in form.get("control_records") or []:
                ctl = dict(c)
                ctl["class_name"] = c.get("class_guess")
                controls.append(_fp_finish_control(ctl))
            forms.append({
                "name": form.get("name") or "表單",
                "caption": form.get("caption"),
                "caption_source": form.get("caption_source"),
                "geometry": form.get("geometry"),
                "geometry_evidence": form.get("geometry_evidence"),
                "pictures": form.get("pictures") or [],
                "runtime_captions": [],
                "appearance": form.get("appearance"),
                "rcdata_id": None,
                "controls": controls,
                "source": "VB4 segment 表單串流解析（證實值）"})
        return forms''',
'''    if ver == 4:
        # 第三十八輪 F：VB4 表單在 segment 內，報告 forms 已含
        # 控制項名稱/類別/幾何/caption（證實值），直接組預覽。
        # v40E: 補容器絕對座標/outside_form/parent_name、
        # caption 缺存預設名（推定，同 VB2/3）、選單/z/字型/
        # 顏色邊框證據（舊版全缺，預覽疊放與隱藏判定失真；
        # appearance 顏色/邊框/Visible 欄位由 decoder 衍生，
        # pid 語意推定分級不灌證實）。
        for form in report.get("forms") or []:
            controls = []
            for c in form.get("control_records") or []:
                ctl = dict(c)
                ctl["class_name"] = c.get("class_guess")
                if ctl.get("caption") is None and ctl.get("name") \\
                        and ctl["class_name"] in (
                            "Label", "CommandButton", "CheckBox",
                            "OptionButton", "Frame"):
                    ctl["caption"] = ctl["name"]
                    ctl["caption_source"] = (
                        "default-name-vb4-absent（推定，"
                        "設計值未證）")
                controls.append(_fp_finish_control(ctl))
            _fgeom = form.get("geometry")
            for _pos, _ctl in enumerate(controls):
                _g = _ctl.get("geometry")
                _pp = _ctl.get("parent_pos")
                _parent = (controls[_pp] if _pp is not None
                           and 0 <= _pp < _pos else None)
                _ctl["parent_name"] = (_parent.get("name")
                                       if _parent else None)
                if _g:
                    _po = ((_parent.get("geometry_abs")
                            or [0, 0])[:2] if _parent else (0, 0))
                    _ctl["geometry_abs"] = [
                        _po[0] + _g[0], _po[1] + _g[1],
                        _g[2], _g[3]]
                    if _fgeom:
                        _a = _ctl["geometry_abs"]
                        _ctl["outside_form"] = not (
                            0 <= _a[0] and 0 <= _a[1]
                            and _a[0] + _a[2] <= _fgeom[2]
                            and _a[1] + _a[3] <= _fgeom[3])
                        _ctl["outside_form_full"] = (
                            _a[0] >= _fgeom[2]
                            or _a[1] >= _fgeom[3]
                            or _a[0] + _a[2] <= 0
                            or _a[1] + _a[3] <= 0)
                else:
                    _ctl["geometry_abs"] = None
            _fp_menu_evidence(controls)
            _fp_zorder_evidence(controls, _fgeom)
            _fp_font_evidence(controls)
            _fp_render_evidence(controls)
            forms.append({
                "name": form.get("name") or "表單",
                "caption": form.get("caption"),
                "caption_source": form.get("caption_source"),
                "geometry": form.get("geometry"),
                "geometry_evidence": form.get("geometry_evidence"),
                "pictures": form.get("pictures") or [],
                "runtime_captions": [],
                "appearance": form.get("appearance"),
                "font": form.get("font"),
                "partial": form.get("partial"),
                "rcdata_id": None,
                "controls": controls,
                "source": "VB4 segment 表單串流解析（證實值）"})
        return forms'''),
# draw: MhTool 按鈕格 + CSPict BorderEffect（generic VBX 前插入）
('''        elif cls in ("PictureBox", "Image", "VBX:PictureClip",''',
'''        elif cls == "VBX:MhTool":
            # v40E GUI 段: MhTool 工具列按鈕格（picarr32/33
            # 圖片陣列張數、prop15/16 列/欄、28/29 按鈕尺寸
            # 已存值；圖片 payload 未抽入 pictures，格內不
            # 冒充圖示，僅繪格線+張數標籤推定）
            canvas.create_rectangle(
                x0, y0, x1, y1, fill=back or "#c0c0c0",
                outline="black", tags=tag)
            _props = app.get("props") or {}
            _arr = _props.get("32") or []
            _n = _arr[1] if len(_arr) > 1 else 0
            _cols = _props.get("16") or (
                _n if width >= height else 1)
            _rows = _props.get("15") or (
                max(1, (_n + _cols - 1) // _cols) if _cols else 1)
            if _n and _cols and _rows:
                for _i in range(min(_n, _cols * _rows)):
                    _cx = x0 + (x1 - x0) * (_i % _cols) / _cols
                    _cy = y0 + (y1 - y0) * (_i // _cols) / _rows
                    canvas.create_rectangle(
                        _cx + 1, _cy + 1,
                        _cx + (x1 - x0) / _cols - 1,
                        _cy + (y1 - y0) / _rows - 1,
                        fill="#c0c0c0", outline="#808080",
                        tags=tag)
            canvas.create_text(
                (x0 + x1) / 2, y1 - 8, text=label or ctl["name"],
                font=font, fill=fore, tags=tag)
        elif cls == "VBX:CSPict":
            # v40E GUI 段: BorderEffect29 enum（0 None 無框/
            # 1 Pop 凸起/2 Drop 內凹，CSPICT.VBX 字串證實）
            _be = app.get("border_effect")
            canvas.create_rectangle(
                x0, y0, x1, y1, fill=back or "#c0c0c0",
                outline="" if _be == 0 else "black",
                width=2 if _be in (1, 2) else 1, tags=tag)
            canvas.create_text(
                (x0 + x1) / 2, (y0 + y1) / 2,
                text=label or ctl["name"], font=font,
                fill=fore, tags=tag)
        elif cls in ("PictureBox", "Image", "VBX:PictureClip",'''),
]
edit(os.path.join(HERE, "pkg_after", "vb1_gui.py"), GUI)
print("part2 done")
