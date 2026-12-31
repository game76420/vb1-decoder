#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v38D patch 第二段: 語意對映 (顏色/邊框/字型/Text/scale)。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
FILES = [os.path.join(HERE, "pkg_after", "vb1_decoder.py"),
         os.path.join(HERE, "pkg_after", "vb1_gui.py")]
EDITS = []
# 顏色對映: CurTimeCtl/MhInput/MhSpread/MHChart Back/Fore
EDITS.append((
    """                    "VBX:MhTool": 40, "VBX:Mh3dCalendar": 2,
                    "VBX:GRAPH": 36}, "證實"),""",
    """                    "VBX:MhTool": 40, "VBX:Mh3dCalendar": 2,
                    "VBX:GRAPH": 36,
                    # 第三十八輪 D：MODEL BackColor 槽
                    "VBX:CurTimeCtl": 2, "VBX:MhInput": 0,
                    "VBX:MhSpread": 2, "VBX:MHChart": 2}, "證實"),"""))
EDITS.append((
    """                    # 第三十六輪 D：MODEL ForeColor 槽
                    "VBX:Mh3dCalendar": 13}, "證實"),""",
    """                    # 第三十六輪 D：MODEL ForeColor 槽
                    "VBX:Mh3dCalendar": 13,
                    # 第三十八輪 D：MODEL ForeColor 槽
                    "VBX:CurTimeCtl": 3, "VBX:MhInput": 12,
                    "VBX:MhSpread": 3, "VBX:MHChart": 14}, "證實"),"""))
# 顏色適用 (common 預設白/黑實際套繪: 時鐘/輸入框/試算表/圖表)
EDITS.append((
    """    "VBX:SSMenu": ("fore_color",),
    "VBX:ClfFld100": ("back_color",),
}""",
    """    "VBX:SSMenu": ("fore_color",),
    "VBX:ClfFld100": ("back_color",),
    # 第三十八輪 D：common Back/Fore 預設實際套繪
    "VBX:CurTimeCtl": ("back_color", "fore_color"),
    "VBX:MhInput": ("back_color", "fore_color"),
    "VBX:MhSpread": ("back_color", "fore_color"),
    "VBX:MHChart": ("back_color", "fore_color"),
}"""))
# 邊框對映 + 預設
EDITS.append((
    """    "VBX:MhTool": (47, "證實"), "VBX:Mh3dCalendar": (28, "證實"),
}""",
    """    "VBX:MhTool": (47, "證實"), "VBX:Mh3dCalendar": (28, "證實"),
    # 第三十八輪 D：MODEL Border/BorderStyle 槽
    # (CurTimeCtl Border14 enum 預設0、MhSpread BorderStyle79
    # 預設0、MHChart BorderStyle3 common-29 預設1)
    "VBX:CurTimeCtl": (14, "證實"), "VBX:MhSpread": (79, "證實"),
    "VBX:MHChart": (3, "證實"),
}"""))
EDITS.append((
    """                      "VBX:MhFileList": 1, "VBX:csPicture": 1}""",
    """                      "VBX:MhFileList": 1, "VBX:csPicture": 1,
                      # 第三十八輪 D：PROPINFO/common-29 預設
                      "VBX:CurTimeCtl": 0, "VBX:MhSpread": 0,
                      "VBX:MHChart": 1}"""))
# 字型槽: CurTimeCtl9/MhSpread10/MHChart10 common font
EDITS.append((
    '"VBX:vsPrinter": 14, "VBX:MhInput": 8',
    '"VBX:vsPrinter": 14, "VBX:MhInput": 8, '
    '"VBX:CurTimeCtl": 9, "VBX:MhSpread": 10, '
    '"VBX:MHChart": 10'))
# vsPrinter 字型組裝 (FontName14 str + FontSize15 f32 +
# FontBold16/Italic17/Underline18 bool)
EDITS.append((
    """    fpid = _FP_FONT_PROP.get(cls, 12)
    font = props.get(fpid)""",
    """    fpid = _FP_FONT_PROP.get(cls, 12)
    font = props.get(fpid)
    if cls == "VBX:vsPrinter" and isinstance(font, str):
        # 第三十八輪 D：vsPrinter FontName14 為 String 槽
        # (MODEL type1)，字型由 14/15/16/17/18 組裝；
        # 舊 font blob 誤讀使 size/flag 為位元垃圾。
        _sz = props.get(15)
        font = (font, _sz if isinstance(_sz, (int, float))
                and 0 < _sz < 200 else 0,
                (1 if props.get(16) else 0)
                | (2 if props.get(17) else 0)
                | (4 if props.get(18) else 0))"""))
# 邊框預設 KeyError 守衛 (MhTool/Mh3dCalendar 缺存未解)
EDITS.append((
    """        elif ok:
            # 文法走完＋槽位缺席＝預設未儲存（描述子預設證實）
            out["border_style_default"] = _FP_BORDER_DEFAULT[cls]
            conf["border_style"] = "預設證實"
            out["border_style_source"] = "default\"""",
    """        elif ok and cls in _FP_BORDER_DEFAULT:
            # 文法走完＋槽位缺席＝預設未儲存（描述子預設證實）
            out["border_style_default"] = _FP_BORDER_DEFAULT[cls]
            conf["border_style"] = "預設證實"
            out["border_style_source"] = "default"
        elif ok:
            # 第三十八輪 D：預設未定案類別缺存維持未解
            # (MhTool/Mh3dCalendar; 舊版 KeyError 潛在缺陷)
            conf["border_style"] = "未解"
            out["border_style_source"] = "none\""""))
# scale_mode 取整數模式
EDITS.append((
    '    out["scale_mode"] = props.get(25) if cls == "Form" else \\\n'
    '        (props.get(26) if cls == "PictureBox" else None)',
    '    _sm = props.get(25) if cls == "Form" else None\n'
    '    out["scale_mode"] = (_sm[0] if isinstance(_sm, list)\n'
    '                         else _sm) if cls == "Form" else \\\n'
    '        (props.get(26) if cls == "PictureBox" else None)'))
# caption 槽 MhSpread85/MHChart4
EDITS.append((
    """                "VBX:MhTool": 48, "VBX:Mh3dCalendar": 3,
                "VBX:VideoSoftIndexTab": 12}.get(out["class_name"])""",
    """                "VBX:MhTool": 48, "VBX:Mh3dCalendar": 3,
                "VBX:VideoSoftIndexTab": 12,
                # 第三十八輪 D：MODEL Caption 槽
                "VBX:MhSpread": 85,
                "VBX:MHChart": 4}.get(out["class_name"])"""))
# MhInput Text28
EDITS.append((
    """    if out["class_name"] == "VBX:VideoSoftElastic" \\
            and out["caption"] is None:""",
    """    if out["class_name"] == "VBX:MhInput":
        # 第三十八輪 D：common-28=Text (LabStats 'Text3'
        # 整鏈走完證實; 缺存空省略未普查, 不判空)
        _tv = _props.get("28")
        if isinstance(_tv, str):
            out["text"] = _tv
            out["text_source"] = (
                "prop28-seq" if _app.get("parse_ok")
                else "prop28-seq-partial（推定）")
            out["text_confidence"] = (
                "證實" if _app.get("parse_ok") else "推定")
    if out["class_name"] == "VBX:VideoSoftElastic" \\
            and out["caption"] is None:"""))
for path in FILES:
    src = open(path, encoding="utf-8").read()
    for i, (old, new) in enumerate(EDITS):
        n = src.count(old)
        if n != 1:
            print(path, "edit", i, "count", n)
            sys.exit(1)
        src = src.replace(old, new)
    open(path, "w", encoding="utf-8").write(src)
    print(path, "ok")
