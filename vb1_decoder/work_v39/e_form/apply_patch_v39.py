#!/usr/bin/env python3
# v39E: 套用到 pkg_after 雙檔 (decoder/gui 共用段同步; GUI 繪製段另標)
import os
HERE=os.path.dirname(os.path.abspath(__file__))
def sub(src, old, new, n=1):
    c=src.count(old)
    assert c==n, (c, old[:80])
    return src.replace(old,new)
for fn in ("vb1_decoder.py","vb1_gui.py"):
    p=os.path.join(HERE,"pkg_after",fn)
    s=open(p,encoding="utf-8").read()
    # 1. GRAPH 36 誤型/誤對映撤銷: MODEL index36=RandomData enum,
    #    Background35/Foreground51 為 palette enum (非 Color 槽)
    s=sub(s,'_fp_pt(["VBX:GRAPH"], [36], "color")',
            '_fp_pt(["VBX:GRAPH"], [36], "u8")  # v39E RandomData enum')
    s=sub(s,'"VBX:MhTool": 40, "VBX:Mh3dCalendar": 2,\n                    "VBX:GRAPH": 36,',
            '"VBX:MhTool": 40, "VBX:Mh3dCalendar": 2,\n'
            '                    # v39E: ImageMan Back2/vsInForm Bar38\n'
            '                    "VBX:ImageMan": 2, "VBX:vsInForm": 38,')
    # fore: vsInForm CapColor43 (接在 MHChart fore 後)
    s=sub(s,'"VBX:MhSpread": 3, "VBX:MHChart": 14}, "證實"),',
            '"VBX:MhSpread": 3, "VBX:MHChart": 14,\n'
            '                    "VBX:vsInForm": 43}, "證實"),')
    # fill: MhTool FillColor41
    s=sub(s,'"fill_color": ({"Shape": 15, "PictureBox": 31, "Form": 30},',
            '"fill_color": ({"Shape": 15, "PictureBox": 31, "Form": 30,\n'
            '                   "VBX:MhTool": 41},')
    # applicable: ImageMan/vsInForm back+fore 預設實際套繪
    s=sub(s,'"VBX:MHChart": ("back_color", "fore_color"),\n}',
            '"VBX:MHChart": ("back_color", "fore_color"),\n'
            '    # v39E: ImageMan/vsInForm 已存色槽 (MODEL 名表)\n'
            '    "VBX:ImageMan": ("back_color",),\n'
            '    "VBX:vsInForm": ("back_color", "fore_color"),\n}')
    # 2. 無 BorderStyle MODEL 類別補列
    s=sub(s,'"VBX:ClfFld100"}',
            '"VBX:ClfFld100",\n'
            '                       # v39E: MODEL 無 BorderStyle 槽\n'
            '                       "VBX:VBMsg", "VBX:VideoSoftAwk",\n'
            '                       "VBX:MsgBlaster", "VBX:CSFORM"}')
    # 3. 無顏色槽類別 (color_evidence _no_color)
    s=sub(s,'"VBX:VBAScroll", "VBX:Init",\n                         "VBX:VBMailslots"))',
            '"VBX:VBAScroll", "VBX:Init",\n'
            '                         "VBX:VBMailslots",\n'
            '                         # v39E: MODEL 無 Back/ForeColor 槽\n'
            '                         "VBX:VBMsg", "VBX:VideoSoftAwk",\n'
            '                         "VBX:MsgBlaster", "VBX:CSFORM",\n'
            '                         "VBX:CSPict"))')
    # 4. 選單 prop11 WindowList / prop12 HelpContextID
    s=sub(s,'    checked = False\n    has_children = False',
            '    checked = False\n    window_list = None\n    help_context_id = None\n'
            '    has_children = False')
    s=sub(s,'''        elif s[i:i + 2] == b"\\xff\\x01" and i + 4 <= len(s):
            event = True''',
            '''        elif b == 11 and i + 1 < len(s) and s[i + 1] in (0, 0xFF):
            # v39E: Menu prop11=WindowList (runtime 屬性表;
            # QDialer mnu0 2 例 0b ff 後接 ff00 整鏈走完)
            window_list = s[i + 1] == 0xFF
            i += 2
        elif b == 12 and i + 5 <= len(s):
            # v39E: Menu prop12=HelpContextID i32 (runtime 屬性表;
            # 92 支 247 例 0c <i32> 後接 ff01/ff00 整鏈走完)
            help_context_id = struct.unpack_from("<i", s, i + 1)[0]
            i += 5
        elif s[i:i + 2] == b"\\xff\\x01" and i + 4 <= len(s):
            event = True''')
    s=sub(s,'"caption_absent": caption_absent,',
            '"caption_absent": caption_absent,\n'
            '            "window_list": window_list,\n'
            '            "help_context_id": help_context_id,')
    # 5. 設計圖示幾何組裝: -37/-38 Left/Top + 336 圖示尺寸 (推定)
    s=sub(s,'    if out["geometry"]:\n        _g = out["geometry"]',
            '''    # v39E: 無 geom8 槽的表單級/非視覺 VBX (MODEL 僅
    # std-37/-38 Left/Top i32, 無 Width/Height 槽), 掃描幾何
    # 為垃圾值 (vsInForm [975,0,1287,29249] 等); 以已存
    # Left/Top + 設計圖示尺寸 336x336 (VBMsg/Init 已存 geom8
    # 實測) 組裝, 分級推定不計證實。
    _icon_geom = {"VBX:vsInForm": (2, 3), "VBX:VideoSoftAwk": (2, 3),
                  "VBX:CSFORM": (1, 2), "VBX:CSPict": (1, 2),
                  "VBX:VBAScroll": (1, 2)}.get(out["class_name"])
    if _icon_geom and (out.get("appearance") or {}).get("parse_ok"):
        _iprops = (out["appearance"] or {}).get("props") or {}
        _il = _iprops.get(str(_icon_geom[0]))
        _it = _iprops.get(str(_icon_geom[1]))
        if isinstance(_il, int) and isinstance(_it, int):
            out["geometry"] = [_il, _it, 336, 336]
            out["geometry_source"] = "design-icon-assembly（推定）"
    if out["geometry"]:
        _g = out["geometry"]''')
    s=sub(s,'    elif src.startswith("non-visual"):\n        kind = "non-visual"',
            '    elif src.startswith("design-icon"):\n'
            '        kind = "design-icon"\n'
            '    elif src.startswith("non-visual"):\n'
            '        kind = "non-visual"')
    s=sub(s,'    if not geometry:\n        confidence, basis = "未解", "無幾何"',
            '''    if kind == "design-icon" and geometry:
        confidence = "推定"
        basis = ("std-37/-38 Left/Top 已存 + 設計圖示尺寸 "
                 "336x336 組裝（v39E，尺寸推定）")
    elif not geometry:
        confidence, basis = "未解", "無幾何"''')
    open(p,"w",encoding="utf-8").write(s)
    print(fn,"patched")
# GUI 繪製段: MhTool FillColor 填色 / ImageMan back 已由通用 back 處理
p=os.path.join(HERE,"pkg_after","vb1_gui.py")
s=open(p,encoding="utf-8").read()
s=sub(s,'        back = app.get("back_color")',
        '        back = app.get("back_color")\n'
        '        if back is None and cls == "VBX:MhTool":\n'
        '            # v39E GUI 段: MhTool FillColor41 已存值填色\n'
        '            back = app.get("fill_color")')
open(p,"w",encoding="utf-8").write(s)
print("gui draw patched")
