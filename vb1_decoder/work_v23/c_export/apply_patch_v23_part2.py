#!/usr/bin/env python3
"""v23-C 第二部分：FRX 序列化/往返/MAK-VBP/屬性補登套用到副本。"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(HERE, "vb1_decoder.py")
src = open(path, encoding="utf-8").read()


def rep(old, new, count=1):
    global src
    assert old in src, "not found: %r" % old[:140]
    src = src.replace(old, new, count)


# bool 名補字型布林
rep('''_EXP_BOOL_NAMES = {"Enabled", "Visible", "Checked", "Default",''',
    '''_EXP_BOOL_NAMES = {"Enabled", "Visible", "Checked", "Default",
                   "FontBold", "FontItalic", "FontStrikethru",
                   "FontUnderline",''')

# 統計欄位
rep("""        self.forms = 0
        self.modules_bas = 0
        self.frx_entries = []""",
    """        self.forms = 0
        self.modules_bas = 0
        self.frx_entries = []
        self.string_frx = 0     # 字串屬性寫入 FRX 記錄數
        self.list_frx = 0       # List/ItemData 寫入 FRX 記錄數""")

# _ExpFrx 類別整段換成 frx_section
frx_section = open(os.path.join(HERE, "frx_section_v23.py"),
                   encoding="utf-8").read()
start = src.index("class _ExpFrx:")
end = src.index("def _exp_stream_pictures")
src = src[:start] + frx_section.rstrip() + "\n\n\n" + src[end:]

# prop_lines: index_done 追蹤
rep("""    geom_done = False
    caption_done = False""",
    """    geom_done = False
    caption_done = False
    index_done = False""")

# pic 分支 custom 旗標（兩處 frx.add）
rep("""            if pic and pic.get("payload") and frx is not None and name:
                ref = frx.add(pic["payload"], cls, name,
                              pic.get("format"))""",
    """            if pic and pic.get("payload") and frx is not None and name:
                ref = frx.add(pic["payload"], cls, name,
                              pic.get("format"),
                              custom=cls.startswith("VBX:"))""")
rep("""            if name and frx is not None:
                ref = frx.add(pic["payload"], cls, name,
                              pic.get("format"))""",
    """            if name and frx is not None:
                ref = frx.add(pic["payload"], cls, name,
                              pic.get("format"),
                              custom=cls.startswith("VBX:"))""")

# 字串/List/ItemData FRX 路由 + 圖片類名稱守衛（在 fmt 之前）
rep("""        text, kind = _exp_fmt_value(version, cls, pid, name, val)""",
    """        # MODEL 圖片類名稱但值為整數（sentinel/長度）：不具名匯出，
        # 避免 IDE 把整數當圖片設定；原始值註解保留。
        if isinstance(val, int) and re.search(
                r"Picture|Icon|Bitmap", name):
            stats.exported_comment += 1
            lines.append(f"' [unresolved] prop_{pid} ({name})"
                         f" = {val!r} (picture-like name, integer"
                         " value preserved)")
            continue
        # List/ItemData 清單值 -> FRX 記錄
        if name in ("List", "ItemData") and isinstance(
                val, (list, tuple)) and frx is not None:
            if name == "List":
                ref = frx.add_list(
                    [str(i).encode("latin1", "replace") for i in val],
                    cls, name)
            else:
                ref = frx.add_itemdata([int(i) for i in val], cls, name)
            lines.append(f"{name} = {ref}   ' [frx-list]")
            stats.exported_named += 1
            stats.list_frx += 1
            if vbx_inferred:
                stats.inferred_prop_names += 1
            continue
        # 多行/控制字元字串（及 VB6 多行 Text）-> FRX 字串記錄，
        # 避免換行破壞 FRM 行結構；格式見 _ExpFrx 註解。
        if isinstance(val, str) and frx is not None:
            multiline_text = target_vb6 and cls == "TextBox" \\
                and name == "Text" and bool(props.get(23))
            needs_frx = multiline_text or any(
                ord(c) < 32 and c not in "\\t" for c in val)
            if needs_frx:
                kind = "text" if (target_vb6 and name == "Text") \\
                    else "caption"
                ref = frx.add_string(
                    val.encode("latin1", "replace"), cls, name, kind)
                lines.append(f"{name} = {ref}   ' [frx-string:"
                             f" {kind} record]")
                stats.exported_named += 1
                stats.string_frx += 1
                if vbx_inferred:
                    stats.inferred_prop_names += 1
                if name == "Caption":
                    caption_done = True
                continue
        text, kind = _exp_fmt_value(version, cls, pid, name, val)""")

# Index 具名後標記，避免推定行重複
rep("""        if name == "Caption":
            caption_done = True
    # 圖片在 pictures 清單但 props 無對應 pic 項（掃描找回者）""",
    """        if name == "Caption":
            caption_done = True
        if name == "Index":
            index_done = True
    # 圖片在 pictures 清單但 props 無對應 pic 項（掃描找回者）""")
rep("""    if ctl.get("array_index") is not None:
        lines.append(f"Index = {int(ctl['array_index'])}")
        stats.inferred_lines += 1""",
    """    if ctl.get("array_index") is not None and not index_done:
        lines.append(f"Index = {int(ctl['array_index'])}")
        stats.inferred_lines += 1""")

open(path, "w", encoding="utf-8").write(src)
print("part2 ok")
