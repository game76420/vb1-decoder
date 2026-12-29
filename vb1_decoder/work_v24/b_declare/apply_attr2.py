src=open('vb1_decoder.py',encoding='utf-8').read()
def rep(o,n):
 global src; assert o in src,o[:70]; src=src.replace(o,n,1)
rep('''        typ = _FP_PROP_TYPES.get((cls, pid))
        if name is not None:
            stats.name_known += 1''',
'''        typ = _FP_PROP_TYPES.get((cls, pid))
        if name is not None:
            stats.name_known += 1
        # 第二十四輪 B 逐類定案（分母不變、resolved 分開計）：
        def _resolved(kind, line):
            stats.resolved_props += 1
            stats.resolved_by_kind[kind] = \\
                stats.resolved_by_kind.get(kind, 0) + 1
            stats.exported_comment += 1
            lines.append(line)
        if cls in ("Form", "PictureBox") and pid in (64, 66, 98) \\
                and val == 0:
            # pid 超出 runtime propmap（Form VB3 長57/PictureBox55、
            # VB1 48/47）、值恆 0、僅容器類別、恆在屬性列尾：
            # 串流結構標記推定，非設計屬性
            _resolved("container_marker",
                      f"' [structural] prop_{pid} = 0 (container "
                      "stream marker, not a design property; inferred)")
            continue
        if cls == "Menu" and pid in (6, 7) and val == 255:
            # prop6=Separator 旗標（Caption="-" 已編碼）、
            # prop7=has_children（選單巢狀已編碼），menu 串流解析定案
            _resolved("menu_structural",
                      f"' [structural] prop_{pid} = 255 ("
                      + ("separator flag, encoded as Caption \\"-\\""
                         if pid == 6 else
                         "has-children flag, encoded as menu nesting")
                      + ")")
            continue
        if cls == "VBX:ClfFld100" and pid == 2:
            _resolved("vbx_geom_prefix",
                      f"' [structural] prop_2 = {val!r} (geometry "
                      "prefix marker, not a design property; inferred)")
            continue
        if cls == "Timer" and pid == 6 and version == 1 \\
                and isinstance(val, int):
            # VB1 Timer prop6 = 打包 Left/Top（2xi16；rodent
            # 0x07F80078=Left120/Top2040、CodeBreaker
            # 0x05280060=Left96/Top1320，皆合理設計座標，推定）
            _left = val & 0xFFFF
            _top = (val >> 16) & 0xFFFF
            if _left >= 0x8000:
                _left -= 0x10000
            if _top >= 0x8000:
                _top -= 0x10000
            lines.append(f"Left = {_left}   ' [inferred: VB1 Timer "
                         "prop6 packed Left/Top]")
            lines.append(f"Top = {_top}   ' [inferred: VB1 Timer "
                         "prop6 packed Left/Top]")
            stats.exported_named += 1
            continue''')
# pic sentinel resolved
rep('''            if ln in (-1, 0) or (pic and pic.get("sentinel")):
                stats.picture_sentinel += 1
                stats.exported_comment += 1''',
'''            if ln in (-1, 0) or (pic and pic.get("sentinel")):
                stats.picture_sentinel += 1
                # 名稱已知、設計時未設定（哨兵）：定案非未解
                stats.resolved_props += 1
                stats.resolved_by_kind["picture_sentinel"] = \\
                    stats.resolved_by_kind.get("picture_sentinel", 0) + 1
                stats.exported_comment += 1''')
# picture-like integer sentinel (Label3D old path / generic)
rep('''        if isinstance(val, int) and re.search(
                r"Picture|Icon|Bitmap", name):
            stats.exported_comment += 1''',
'''        if isinstance(val, int) and re.search(
                r"Picture|Icon|Bitmap", name):
            if val == 0:
                stats.resolved_props += 1
                stats.resolved_by_kind["picture_sentinel"] = \\
                    stats.resolved_by_kind.get("picture_sentinel", 0) + 1
            stats.exported_comment += 1''')
open('vb1_decoder.py','w',encoding='utf-8').write(src); print('ok')
