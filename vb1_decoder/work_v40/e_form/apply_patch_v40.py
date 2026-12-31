#!/usr/bin/env python3
# v40E 套用編輯到 pkg_after 副本（共用段雙檔同步＋decoder VB4＋gui 預覽）
import io, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))

def edit(path, pairs):
    s = io.open(path, encoding="utf-8").read()
    for old, new in pairs:
        if s.count(old) != 1:
            raise SystemExit(f"{path}: count={s.count(old)} for {old[:80]!r}")
        s = s.replace(old, new)
    io.open(path, "w", encoding="utf-8").write(s)
    print("edited", path, len(pairs))

SHARED = [
# 1) _fp_appearance 拆出 from_props（VB4 共用衍生段）
('''def _fp_appearance(stream, class_name):
    """外觀屬性 dict（JSON 可序列化）：顏色/字型/邊框/對齊/
    Enabled/Visible/Default/Cancel/Value/TabIndex/ScaleMode/Tag，
    每欄附 confidence（證實/推定/未解）；缺值欄位為 None，
    不把預設值冒充解析值。props 原始值保留供判讀。"""
    props, ok, err = _fp_parse_props(stream, class_name)
    cls = class_name or ""''',
'''def _fp_appearance(stream, class_name):
    """外觀屬性 dict（JSON 可序列化）：顏色/字型/邊框/對齊/
    Enabled/Visible/Default/Cancel/Value/TabIndex/ScaleMode/Tag，
    每欄附 confidence（證實/推定/未解）；缺值欄位為 None，
    不把預設值冒充解析值。props 原始值保留供判讀。"""
    props, ok, err = _fp_parse_props(stream, class_name)
    return _fp_appearance_from_props(props, class_name, ok, err)


def _fp_appearance_from_props(props, class_name, ok, err,
                              font_override=None, tier_cap=None):
    """v40E：由已解析 props 衍生 appearance（VB4 屬性串流
    共用；tier_cap="推定" 時證實/預設證實一律降推定/預設推定，
    font_override 字型物件形證實除外）。"""
    cls = class_name or ""'''),
# 2) font_override + font_default 類別擴充
('''    out["font_default"] = None
    if out["font"] is None and ok and cls in _FP_FONT_PROP:''',
'''    if font_override:
        # v40E VB4 Font 物件（名稱/大小/weight 字面儲存，
        # pid 表＋物件形證實；italic/underline 旗標區未定案
        # 不猜，僅 bold=weight>=700）
        _fo = font_override
        out["font"] = {"name": _fo.get("name"),
                       "size": _fo.get("size"),
                       "flag": 1 if _fo.get("bold") else 0,
                       "bold": bool(_fo.get("bold")),
                       "italic": False, "underline": False,
                       "strikethrough": False,
                       "style_bits": 1 if _fo.get("bold") else 0,
                       "flag_high": 0,
                       "weight": _fo.get("weight")}
        conf["font"] = "證實"
        conf["font_style"] = "推定"
    out["font_default"] = None
    # v40E: 字型槽 pid12 類別（Label/Check/Option/Frame/
    # TextBox/ComboBox runtime propmap、SS*/Label3D MODEL
    # FontName12）缺存同列 font_default 推定（預覽套用；
    # 分級維持預設推定不計證實，同 v26 定案）
    if out["font"] is None and ok and (
            cls in _FP_FONT_PROP or cls in (
                "Label", "CheckBox", "OptionButton", "Frame",
                "TextBox", "ComboBox", "VBX:SSCommand",
                "VBX:SSCheck", "VBX:SSOption", "VBX:SSFrame",
                "VBX:Label3D")):'''),
# 3) 特殊顏色/邊框欄 + tier_cap 降級（return 前）
('''    out["color_candidates"] = {
        str(pid): _fp_color_hex(props[pid])
        for pid in (18, 19, 21, 22, 23, 24, 35)
        if cls == "VBX:MhThreed" and pid in props}
    return out''',
'''    out["color_candidates"] = {
        str(pid): _fp_color_hex(props[pid])
        for pid in (18, 19, 21, 22, 23, 24, 35)
        if cls == "VBX:MhThreed" and pid in props}
    # v40E: Mh3dCalendar 顏色槽（MHGCAL.VBX MODEL 名表證實：
    # BorderColor27/FillColor29/LightColor31/ShadowColor32/
    # TextColor33/HighColor43/HighBackColor67，type Color）。
    # ForeColor13 缺存時文字色=TextColor33 已存值證實；
    # BackColor2 缺存時底色以 FillColor29 近似（語意推定）。
    if cls == "VBX:Mh3dCalendar":
        if out.get("fore_color") is None and 33 in props:
            out["fore_color"] = _fp_color_hex(props[33])
            out["fore_color_raw"] = props[33]
            out["fore_color_default"] = None
            out["fore_color_source"] = "stored-textcolor33"
            conf["fore_color"] = base
        if out.get("back_color") is None and 29 in props:
            out["back_color"] = _fp_color_hex(props[29])
            out["back_color_raw"] = props[29]
            out["back_color_default"] = None
            out["back_color_source"] = "stored-fillcolor29"
            conf["back_color"] = "推定"
        for _fld, _pid in (("border_color", 27),
                           ("light_color", 31),
                           ("shadow_color", 32),
                           ("high_color", 43),
                           ("high_back_color", 67)):
            if _pid in props:
                out[_fld] = _fp_color_hex(props[_pid])
                out[_fld + "_raw"] = props[_pid]
                conf[_fld] = base
    # v40E: GRAPH Background35/Foreground51 palette enum
    # （GRAPH.VBX MODEL 名表＋enum 字串靜態提取：0 Black/
    # 1 Blue/2 Green/3 Cyan/4 Red/5 Magenta/6 Brown/
    # 7 Light Gray/8 Dark Gray/9 Light Blue/10 Light Green/
    # 11 Light Cyan/12 Light Red/13 Light Magenta/14 Yellow/
    # 15 White，Foreground 16=Undefined；MODEL 預設
    # Background15/Foreground16）。名稱證實、實際 RGB 色階
    # 為 VGA palette 近似，分級推定不計證實。
    if cls == "VBX:GRAPH":
        _pal = [(0, "Black", "#000000"), (1, "Blue", "#0000aa"),
                (2, "Green", "#00aa00"), (3, "Cyan", "#00aaaa"),
                (4, "Red", "#aa0000"), (5, "Magenta", "#aa00aa"),
                (6, "Brown", "#aa5500"),
                (7, "Light Gray", "#aaaaaa"),
                (8, "Dark Gray", "#555555"),
                (9, "Light Blue", "#5555ff"),
                (10, "Light Green", "#55ff55"),
                (11, "Light Cyan", "#55ffff"),
                (12, "Light Red", "#ff5555"),
                (13, "Light Magenta", "#ff55ff"),
                (14, "Yellow", "#ffff55"),
                (15, "White", "#ffffff")]
        _palmap = {i: (n, h) for i, n, h in _pal}
        _bg = props.get(35, 15 if ok else None)
        _fg = props.get(51, 16 if ok else None)
        out["graph_background"] = _bg
        out["graph_foreground"] = _fg
        out["graph_background_name"] = (
            _palmap.get(_bg, (None, None))[0])
        out["graph_foreground_name"] = (
            _palmap.get(_fg, ("Undefined", None))[0]
            if _fg == 16 else _palmap.get(_fg, (None, None))[0])
        if _bg in _palmap:
            out["back_color"] = _palmap[_bg][1]
            out["back_color_raw"] = _bg
            out["back_color_default"] = None
            out["back_color_source"] = (
                "stored-palette-enum35" if 35 in props
                else "default-palette-enum35")
            conf["back_color"] = "推定"
        if _fg in _palmap:
            out["fore_color"] = _palmap[_fg][1]
            out["fore_color_raw"] = _fg
            out["fore_color_default"] = None
            out["fore_color_source"] = "stored-palette-enum51"
            conf["fore_color"] = "推定"
    # v40E: CSPict BorderEffect29 enum（CSPICT.VBX MODEL
    # 名表＋enum 字串：0 None/1 Pop/2 Drop，預設 0）
    if cls == "VBX:CSPict":
        _be = props.get(29, 0 if ok else None)
        out["border_effect"] = _be
        out["border_effect_name"] = {0: "None", 1: "Pop",
                                      2: "Drop"}.get(_be)
        out["border_effect_source"] = (
            "stored" if 29 in props
            else "default" if ok else "none")
        conf["border_effect"] = (
            base if 29 in props
            else "預設證實" if ok else "未解")
    if tier_cap:
        # v40E VB4：pid 語意為 VB3 propmap 同序推定，整體
        # 降級；font_override 字型物件形證實保留
        for _k in list(conf):
            if font_override and _k == "font":
                continue
            if conf[_k] == "證實":
                conf[_k] = tier_cap
            elif conf[_k] == "預設證實":
                conf[_k] = "預設" + tier_cap
    return out'''),
# 4) render evidence CSPict border band
('''        _vsinform_frame = bool(
            not _nd and _c.get("geometry")
            and _c.get("class_name") == "VBX:vsInForm"
            and _app.get("parse_ok")
            and "28" in _props and "29" in _props)''',
'''        _vsinform_frame = bool(
            not _nd and _c.get("geometry")
            and _c.get("class_name") == "VBX:vsInForm"
            and _app.get("parse_ok")
            and "28" in _props and "29" in _props)
        # v40E: CSPict BorderEffect29 enum 已存/預設證實
        # （0 None/1 Pop/2 Drop，CSPICT.VBX enum 字串）
        _cspict_effect = bool(
            not _nd and _c.get("geometry")
            and _c.get("class_name") == "VBX:CSPict"
            and _app.get("parse_ok")
            and (_app.get("confidence") or {}).get(
                "border_effect") in ("證實", "預設證實"))'''),
('''            "confidence": ("證實" if (_nd or _no_border or _cgbox
                                      or _bevel_col
                                      or _vsinform_frame)
                           else "推定"),''',
'''            "confidence": ("證實" if (_nd or _no_border or _cgbox
                                      or _bevel_col
                                      or _vsinform_frame
                                      or _cspict_effect)
                           else "推定"),'''),
('''                           else "border_vsinform_frame_stored_"
                                "proven" if _vsinform_frame''',
'''                           else "border_vsinform_frame_stored_"
                                "proven" if _vsinform_frame
                           else "border_cspict_effect_stored_"
                                "proven" if _cspict_effect'''),
]

for fn in ("vb1_decoder.py", "vb1_gui.py"):
    edit(os.path.join(HERE, "pkg_after", fn), SHARED)
print("shared done")
