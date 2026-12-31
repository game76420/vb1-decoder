#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v38D patch 第三段: IndexTab BorderWidth 邊框欄位。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
FILES = [os.path.join(HERE, "pkg_after", "vb1_decoder.py"),
         os.path.join(HERE, "pkg_after", "vb1_gui.py")]
EDITS = [(
    """    "VBX:VideoSoftElastic": {"bevel_inner": (29, 3),
                             "bevel_outer": (30, 2),
                             "bevel_border_width": (26, 6)},
}""",
    """    "VBX:VideoSoftElastic": {"bevel_inner": (29, 3),
                             "bevel_outer": (30, 2),
                             "bevel_border_width": (26, 6)},
    # 第三十八輪 D：VideoSoftIndexTab 無 BorderStyle 槽，
    # 邊框由 BorderWidth47 (MODEL PROPINFO 預設0) +
    # TabOutlineColor46 決定；stored 值證實計邊框子帶。
    "VBX:VideoSoftIndexTab": {"border_width": (47, 0)},
}""")]
EDITS.append((
    """    out["border_width"] = props.get(14) if cls == "Shape" else \\
        (props.get(12) if cls == "Line" else None)""",
    """    if cls == "Shape":
        out["border_width"] = props.get(14)
    elif cls == "Line":
        out["border_width"] = props.get(12)
    # 其餘類別保留 bevel 段已指派值 (IndexTab BorderWidth47)"""))
for path in FILES:
    src = open(path, encoding="utf-8").read()
    for i, (old, new) in enumerate(EDITS):
        if src.count(old) != 1:
            print(path, "edit", i, "count", src.count(old))
            sys.exit(1)
        src = src.replace(old, new)
    open(path, "w", encoding="utf-8").write(src)
    print(path, "ok")
