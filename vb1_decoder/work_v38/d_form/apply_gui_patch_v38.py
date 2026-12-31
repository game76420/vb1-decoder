#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v38D GUI 段 patch (僅 vb1_gui.py 繪製段, 與共用段分開標明)。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(HERE, "pkg_after", "vb1_gui.py")
src = open(path, encoding="utf-8").read()
EDITS = [
    # MhInput Text 繪製
    ("""        label = caption if clean else (caption or ctl["name"])""",
     """        label = caption if clean else (caption or ctl["name"])
        if cls == "VBX:MhInput" and ctl.get("text"):
            # 第三十八輪 D GUI 段：MhInput Text28 繪出
            label = ctl["text"]"""),
    # MhSpread/MHChart 底色/邊框照解析值
    ("""            elif cls in ("VBX:MhSpread", "VBX:MHChart",
                         "VBX:Mh3dCalendar"):
                canvas.create_rectangle(x0, y0, x1, y1, fill="white",
                                        outline="black", tags=tag)""",
     """            elif cls in ("VBX:MhSpread", "VBX:MHChart",
                         "VBX:Mh3dCalendar"):
                # 第三十八輪 D GUI 段：底色/邊框照解析有效值
                _sbs = app.get("border_style")
                if _sbs is None:
                    _sbs = app.get("border_style_default")
                canvas.create_rectangle(
                    x0, y0, x1, y1, fill=back or "white",
                    outline="" if _sbs == 0 else "black", tags=tag)"""),
    # IndexTab BorderWidth
    ("""            elif cls == "VBX:VideoSoftIndexTab":
                canvas.create_rectangle(x0, y0 + 14, x1, y1,
                                        fill=back or "#c0c0c0",
                                        outline="#808080", tags=tag)
                canvas.create_rectangle(x0, y0, x0 + min(90, x1 - x0),
                                        y0 + 14, fill=back or "#c0c0c0",
                                        outline="#808080", tags=tag)""",
     """            elif cls == "VBX:VideoSoftIndexTab":
                # 第三十八輪 D GUI 段：BorderWidth47 線寬
                _ibw = app.get("border_width")
                if _ibw is None:
                    _ibw = app.get("border_width_default") or 0
                canvas.create_rectangle(
                    x0, y0 + 14, x1, y1, fill=back or "#c0c0c0",
                    outline="#808080" if _ibw else "",
                    width=max(1, min(5, _ibw)), tags=tag)
                canvas.create_rectangle(
                    x0, y0, x0 + min(90, x1 - x0), y0 + 14,
                    fill=back or "#c0c0c0",
                    outline="#808080" if _ibw else "",
                    width=max(1, min(5, _ibw)), tags=tag)"""),
    # CurTimeCtl Border
    ("""            else:  # CurTimeCtl 時鐘標籤
                canvas.create_rectangle(x0, y0, x1, y1,
                                        fill=back or "#c0c0c0",
                                        outline="#808080", tags=tag)""",
     """            else:  # CurTimeCtl 時鐘標籤
                # 第三十八輪 D GUI 段：Border14 邊框
                _cbs = app.get("border_style")
                if _cbs is None:
                    _cbs = app.get("border_style_default")
                canvas.create_rectangle(
                    x0, y0, x1, y1, fill=back or "#c0c0c0",
                    outline="" if _cbs == 0 else "#808080", tags=tag)"""),
]
for i, (old, new) in enumerate(EDITS):
    if src.count(old) != 1:
        print("edit", i, "count", src.count(old)); sys.exit(1)
    src = src.replace(old, new)
open(path, "w", encoding="utf-8").write(src)
print("gui patch ok")
