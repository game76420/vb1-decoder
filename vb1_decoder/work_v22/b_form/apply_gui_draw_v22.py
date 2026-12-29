#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v22 B GUI 繪製段 patch（只套 gui_v22.py）。"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(HERE, "gui_v22.py"); s = open(p, encoding="utf-8").read()
def sub(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old[:90])
    s = s.replace(old, new)

# SSPanel 九宮格對齊（Alignment prop36，THREED 列舉證實）
sub('''            if caption:
                canvas.create_text(
                    (x0 + x1) / 2, (y0 + y1) / 2,
                    text=self._wrap_clip(caption, font,
                                         max(x1 - x0 - 6, 10),
                                         max(y1 - y0 - 4, 8)),
                    font=font, fill=fore, justify="center", tags=tag)''',
'''            if caption:
                # 第二十二輪 B：SSPanel Alignment 九宮格（prop36，
                # THREED.VBX 列舉：0-2 左上/中/下、3-5 右、6-8 中；
                # 舊版一律置中，儲存值非 7 者 271 例位置錯誤）。
                # 無儲存值預設推定中中（7）。
                _al = app.get("alignment")
                _al = 7 if _al is None else _al
                _col, _row = _al // 3, _al % 3  # 0左1右2中 / 0上1中2下
                _tx = (x0 + 4 if _col == 0 else x1 - 4 if _col == 1
                       else (x0 + x1) / 2)
                _ty = (y0 + 3 if _row == 0 else y1 - 3 if _row == 2
                       else (y0 + y1) / 2)
                _anc = (("nw", "w", "sw") if _col == 0 else
                        ("ne", "e", "se") if _col == 1 else
                        ("n", "", "s"))[_row] or "center"
                _just = ("left" if _col == 0 else
                         "right" if _col == 1 else "center")
                canvas.create_text(
                    _tx, _ty, anchor=_anc,
                    text=self._wrap_clip(caption, font,
                                         max(x1 - x0 - 8, 1),
                                         max(y1 - y0 - 6, 1)),
                    font=font, fill=fore, justify=_just, tags=tag)''')

# SSFrame 對齊（prop22 0左1右2中；儲存 2 者 50 例舊版畫左）
sub('''            if caption:
                tw = min(max(len(caption) * 7 + 8, 30), x1 - x0 - 8)
                canvas.create_rectangle(x0 + 6, y0, x0 + 6 + tw,
                                        y0 + 13,
                                        fill=back or "#c0c0c0",
                                        outline="", tags=tag)
                canvas.create_text(
                    x0 + 8, y0 + 6, anchor="w",
                    text=self._clip_single(caption, font,
                                           x1 - x0 - 16),
                    font=font, fill=fore, tags=tag)''',
'''            if caption:
                # 第二十二輪 B：SSFrame Alignment（prop22，THREED
                # 列舉 0左/1右/2中；儲存 2 者 50 例）
                _al = app.get("alignment") or 0
                _txt = self._clip_single(caption, font, x1 - x0 - 16)
                tw = min(self._text_measure(font, _txt)[0] + 8,
                         max(x1 - x0 - 8, 1))
                _bx = (x0 + 6 if _al == 0 else x1 - 6 - tw
                       if _al == 1 else (x0 + x1 - tw) / 2)
                canvas.create_rectangle(_bx, y0, _bx + tw, y0 + 13,
                                        fill=back or "#c0c0c0",
                                        outline="", tags=tag)
                canvas.create_text(
                    _bx + 4, y0 + 6, anchor="w", text=_txt,
                    font=font, fill=fore, tags=tag)''')

# SSCheck/SSOption 對齊=1 方框右置
sub('''        elif cls in ("VBX:SSCheck", "VBX:SSOption"):
            box = min(13, max(y1 - y0 - 2, 8))
            if cls == "VBX:SSCheck":
                canvas.create_rectangle(x0, y0 + 1, x0 + box, y0 + 1 + box,
                                        fill="white", outline="black",
                                        tags=tag)
            else:
                canvas.create_oval(x0, y0 + 1, x0 + box, y0 + 1 + box,
                                   fill="white", outline="black", tags=tag)
            if (ctl.get("vbx") or {}).get("checked_candidate"):
                canvas.create_oval(x0 + 3, y0 + 4, x0 + box - 3,
                                   y0 + box - 2, fill="black",
                                   outline="", tags=tag)
            canvas.create_text(
                x0 + box + 4, (y0 + y1) / 2, anchor="w",''',
'''        elif cls in ("VBX:SSCheck", "VBX:SSOption"):
            box = min(13, max(y1 - y0 - 2, 8))
            # 第二十二輪 B：Alignment prop23=1 右置方框（THREED 列舉）
            _right = (app.get("alignment") or 0) == 1
            _bx = x1 - box if _right else x0
            if cls == "VBX:SSCheck":
                canvas.create_rectangle(_bx, y0 + 1, _bx + box,
                                        y0 + 1 + box, fill="white",
                                        outline="black", tags=tag)
            else:
                canvas.create_oval(_bx, y0 + 1, _bx + box, y0 + 1 + box,
                                   fill="white", outline="black", tags=tag)
            if (ctl.get("vbx") or {}).get("checked_candidate"):
                canvas.create_oval(_bx + 3, y0 + 4, _bx + box - 3,
                                   y0 + box - 2, fill="black",
                                   outline="", tags=tag)
            canvas.create_text(
                (x0 if _right else x0 + box + 4), (y0 + y1) / 2,
                anchor="w",''')

# ctCHECK 對齊=1（6 例）+ Value prop31=255 勾選
sub('''            if cls == "VBX:ctCHECK":
                _bw = min(13, max(8, y1 - y0 - 4))
                canvas.create_rectangle(
                    x0 + 1, (y0 + y1) / 2 - _bw / 2, x0 + 1 + _bw,
                    (y0 + y1) / 2 + _bw / 2, fill="white",
                    outline="black", tags=tag)
                canvas.create_text(
                    x0 + _bw + 5, (y0 + y1) / 2, anchor="w",
                    text=self._clip_single(label, font,
                                           x1 - x0 - _bw - 8),
                    font=font, fill=fore, tags=tag)''',
'''            if cls == "VBX:ctCHECK":
                _bw = min(13, max(8, y1 - y0 - 4))
                # 第二十二輪 B：Alignment prop29=1 右置（6 例，
                # CTCHECK.VBX 列舉 0左/1右）；Value prop31=255 勾選
                _right = (app.get("alignment") or 0) == 1
                _bx = x1 - 1 - _bw if _right else x0 + 1
                _by = (y0 + y1) / 2 - _bw / 2
                canvas.create_rectangle(
                    _bx, _by, _bx + _bw, _by + _bw, fill="white",
                    outline="black", tags=tag)
                if (app.get("props") or {}).get("31"):
                    canvas.create_line(_bx + 2, _by + 2,
                                       _bx + _bw - 2, _by + _bw - 2,
                                       fill=fore, width=2, tags=tag)
                    canvas.create_line(_bx + _bw - 2, _by + 2,
                                       _bx + 2, _by + _bw - 2,
                                       fill=fore, width=2, tags=tag)
                canvas.create_text(
                    (x0 if _right else x0 + _bw + 5), (y0 + y1) / 2,
                    anchor="w",
                    text=self._clip_single(label, font,
                                           x1 - x0 - _bw - 8),
                    font=font, fill=fore, tags=tag)''')

# BL3DPush 對齊
sub('''                canvas.create_text(
                    (x0 + x1) / 2, (y0 + y1) / 2,
                    text=self._clip_single(label, font, x1 - x0 - 6),
                    font=font, fill=fore, tags=tag)
            elif cls == "VBX:ctTIPS":''',
'''                # 第二十二輪 B：BL3DPush Alignment prop27
                # （BLFX10 列舉 0左/1右/2中，預設推定中）
                _al = app.get("alignment")
                _tx, _anc = (((x0 + 4, "w") if _al == 0 else
                              (x1 - 4, "e") if _al == 1 else
                              ((x0 + x1) / 2, "center"))
                             if cls == "VBX:BL3DPush"
                             else ((x0 + x1) / 2, "center"))
                canvas.create_text(
                    _tx, (y0 + y1) / 2, anchor=_anc,
                    text=self._clip_single(label, font, x1 - x0 - 6),
                    font=font, fill=fore, tags=tag)
            elif cls == "VBX:ctTIPS":''')

# SSRibbon 斜邊框（圖片分支後補 bevel + Value 按下態）
sub('''                drawn = self._draw_picture(
                    canvas, pic, x0, y0, x1, y1, mode, tag)''',
'''                drawn = self._draw_picture(
                    canvas, pic, x0, y0, x1, y1, mode, tag)
                if cls == "VBX:SSRibbon":
                    # 第二十二輪 B：Ribbon 為切換按鈕（THREED MODEL
                    # Value prop14/PictureUp prop17），圖片外補斜邊；
                    # Value 非 0 為按下態（內凹，推定）
                    _pressed = bool((app.get("props") or {}).get("14"))
                    _hi, _lo = (("#404040", "white") if _pressed
                                else ("white", "#404040"))
                    canvas.create_line(x0, y0, x1, y0, fill=_hi, tags=tag)
                    canvas.create_line(x0, y0, x0, y1, fill=_hi, tags=tag)
                    canvas.create_line(x0, y1, x1, y1, fill=_lo, tags=tag)
                    canvas.create_line(x1, y0, x1, y1, fill=_lo, tags=tag)''')

# 未裁切名稱文字：Grid/GRAPH/TxtWnd
sub('''            canvas.create_text(x0 + 3, y0 + 3, anchor="nw",
                               text=f"{ctl['name']} {cls}",
                               font=font, fill="#404040", tags=tag)''',
'''            canvas.create_text(
                x0 + 3, y0 + 3, anchor="nw",
                text=self._clip_single(f"{ctl['name']} {cls}", font,
                                       x1 - x0 - 6),
                font=font, fill="#404040", tags=tag)''')
sub('''            canvas.create_text(x0 + 3, y0 + 3, anchor="nw",
                               text=f"{ctl['name']} GRAPH（近似）",
                               font=font, fill="#404040", tags=tag)''',
'''            canvas.create_text(
                x0 + 3, y0 + 3, anchor="nw",
                text=self._clip_single(f"{ctl['name']} GRAPH（近似）",
                                       font, x1 - x0 - 6),
                font=font, fill="#404040", tags=tag)''')
sub('''            canvas.create_text(x0 + 3, y1 - 12, anchor="sw",
                               text=f"{ctl['name']} TxtWnd（近似）",
                               font=font, fill="#00c000", tags=tag)''',
'''            canvas.create_text(
                x0 + 3, y1 - 12, anchor="sw",
                text=self._clip_single(f"{ctl['name']} TxtWnd（近似）",
                                       font, x1 - x0 - 6),
                font=font, fill="#00c000", tags=tag)''')
# VideoSoftElastic caption 換行裁切（舊 width 換行但高度溢出）
sub('''            canvas.create_text(
                x0 + 4, y0 + 3, anchor="nw",
                text=(caption or ctl["name"])[:40], font=font,
                fill=fore if caption else "#606060",
                width=max(x1 - x0 - 8, 10), tags=tag)''',
'''            canvas.create_text(
                x0 + 4, y0 + 3, anchor="nw",
                text=self._wrap_clip(caption or ctl["name"], font,
                                     max(x1 - x0 - 8, 1),
                                     max(y1 - y0 - 6, 1)),
                font=font, fill=fore if caption else "#606060",
                tags=tag)''')
# 通用 else caption 換行裁切
sub('''            if caption:
                canvas.create_text(
                    x0 + 3, y0 + 3, anchor="nw", text=caption[:60],
                    font=font, fill=fore,
                    width=max(x1 - x0 - 6, 10), tags=tag)''',
'''            if caption:
                canvas.create_text(
                    x0 + 3, y0 + 3, anchor="nw",
                    text=self._wrap_clip(caption, font,
                                         max(x1 - x0 - 6, 1),
                                         max(y1 - y0 - 6, 1)),
                    font=font, fill=fore, tags=tag)''')

# 新 VBX 外觀分支（未覆蓋視覺類別，類別語意推定）
sub('''        else:
            canvas.create_rectangle(
                x0, y0, x1, y1, fill=back or "#c0c0c0",
                outline="#808080",
                dash=() if clean else (4, 2), tags=tag)''',
'''        elif cls in ("VBX:MhFileList", "VBX:SSFile", "VBX:SSDir",
                     "VBX:SSDrive", "VBX:Editor", "VBX:MhInput",
                     "VBX:MhSpread", "VBX:MHChart", "VBX:Mh3dCalendar",
                     "VBX:csPicture", "VBX:ImageMan", "VBX:MhState",
                     "VBX:MhTool", "VBX:MhCommand", "VBX:HMeter",
                     "VBX:Gauge", "VBX:VideoSoftIndexTab",
                     "VBX:CurTimeCtl", "VBX:VBAScroll", "VBX:vsPrinter",
                     "VBX:StatusBar"):
            # 第二十二輪 B：未覆蓋視覺 VBX 分支（126 支 drawn：
            # MhFileList/csPicture 各 3、vsPrinter/MhState/MhTool/
            # MhCommand 各 2、其餘各 1；舊版全落通用灰框）。
            # 類別語意推定，幾何/顏色/caption 為解析值。
            if cls in ("VBX:MhFileList", "VBX:SSFile", "VBX:SSDir",
                       "VBX:Editor", "VBX:MhInput"):
                canvas.create_rectangle(x0, y0, x1, y1, fill="white",
                                        outline="black", tags=tag)
                _lh = max(12, self._text_measure(font, "Ag")[1])
                _row = y0 + 2
                while _row + _lh < y1 - 2:
                    canvas.create_line(x0 + 3, _row + _lh - 3,
                                       x1 - 3, _row + _lh - 3,
                                       fill="#e0e0e0", tags=tag)
                    _row += _lh
            elif cls == "VBX:SSDrive":
                canvas.create_rectangle(x0, y0, x1, y1, fill="white",
                                        outline="black", tags=tag)
                _bw = max(12, min(18, y1 - y0))
                canvas.create_rectangle(x1 - _bw, y0, x1, y1,
                                        fill="#c0c0c0", outline="black",
                                        tags=tag)
                canvas.create_polygon(
                    x1 - _bw / 2 - 4, (y0 + y1) / 2 - 2,
                    x1 - _bw / 2 + 4, (y0 + y1) / 2 - 2,
                    x1 - _bw / 2, (y0 + y1) / 2 + 3,
                    fill="black", tags=tag)
            elif cls in ("VBX:MhSpread", "VBX:MHChart",
                         "VBX:Mh3dCalendar"):
                canvas.create_rectangle(x0, y0, x1, y1, fill="white",
                                        outline="black", tags=tag)
                for _k in range(1, 6):
                    gx = x0 + (x1 - x0) * _k / 6
                    gy = y0 + (y1 - y0) * _k / 6
                    canvas.create_line(gx, y0, gx, y1,
                                       fill="#c0c0c0", tags=tag)
                    canvas.create_line(x0, gy, x1, gy,
                                       fill="#c0c0c0", tags=tag)
                canvas.create_rectangle(
                    x0, y0, x1, y0 + min(16, (y1 - y0) / 6),
                    fill="#c0c0c0", outline="", tags=tag)
            elif cls in ("VBX:csPicture", "VBX:ImageMan"):
                canvas.create_rectangle(x0, y0, x1, y1,
                                        fill=back or "#e8e8e8",
                                        outline="black", tags=tag)
                canvas.create_line(x0, y0, x1, y1, fill="#a0a0a0",
                                   tags=tag)
                canvas.create_line(x0, y1, x1, y0, fill="#a0a0a0",
                                   tags=tag)
            elif cls in ("VBX:MhState", "VBX:MhTool", "VBX:MhCommand"):
                canvas.create_rectangle(x0, y0, x1, y1,
                                        fill=back or "#c0c0c0",
                                        outline="black", tags=tag)
                canvas.create_line(x0 + 1, y0 + 1, x1 - 1, y0 + 1,
                                   fill="white", tags=tag)
                canvas.create_line(x0 + 1, y0 + 1, x0 + 1, y1 - 1,
                                   fill="white", tags=tag)
                canvas.create_line(x0 + 1, y1 - 1, x1 - 1, y1 - 1,
                                   fill="#404040", tags=tag)
                canvas.create_line(x1 - 1, y0 + 1, x1 - 1, y1 - 1,
                                   fill="#404040", tags=tag)
            elif cls in ("VBX:HMeter", "VBX:Gauge"):
                canvas.create_rectangle(x0, y0, x1, y1, fill="white",
                                        outline="black", tags=tag)
                if (x1 - x0) >= (y1 - y0):
                    canvas.create_rectangle(
                        x0 + 2, y0 + 2, x0 + (x1 - x0) / 2, y1 - 2,
                        fill="#3050a0", outline="", tags=tag)
                else:
                    canvas.create_rectangle(
                        x0 + 2, (y0 + y1) / 2, x1 - 2, y1 - 2,
                        fill="#3050a0", outline="", tags=tag)
            elif cls == "VBX:VideoSoftIndexTab":
                canvas.create_rectangle(x0, y0 + 14, x1, y1,
                                        fill=back or "#c0c0c0",
                                        outline="#808080", tags=tag)
                canvas.create_rectangle(x0, y0, x0 + min(90, x1 - x0),
                                        y0 + 14, fill=back or "#c0c0c0",
                                        outline="#808080", tags=tag)
            elif cls == "VBX:VBAScroll":
                canvas.create_rectangle(x0, y0, x1, y1, fill="#e8e8e8",
                                        outline="black", tags=tag)
                canvas.create_rectangle(
                    x0, y0, x1, y0 + min(16, (y1 - y0) / 2),
                    fill="#c0c0c0", outline="black", tags=tag)
                canvas.create_rectangle(
                    x0, y1 - min(16, (y1 - y0) / 2), x1, y1,
                    fill="#c0c0c0", outline="black", tags=tag)
            elif cls == "VBX:vsPrinter":
                canvas.create_rectangle(x0, y0, x1, y1, fill="white",
                                        outline="black", tags=tag)
                canvas.create_rectangle(x0 + 6, y0 + 6, x1 - 6, y1 - 6,
                                        fill="", outline="#c0c0c0",
                                        tags=tag)
            elif cls == "VBX:StatusBar":
                canvas.create_rectangle(x0, y0, x1, y1, fill="#c0c0c0",
                                        outline="#808080", tags=tag)
                canvas.create_line(x0, y0 + 1, x1, y0 + 1,
                                   fill="white", tags=tag)
            else:  # CurTimeCtl 時鐘標籤
                canvas.create_rectangle(x0, y0, x1, y1,
                                        fill=back or "#c0c0c0",
                                        outline="#808080", tags=tag)
            if label:
                canvas.create_text(
                    x0 + 3, y0 + 2, anchor="nw",
                    text=self._clip_single(label, font, x1 - x0 - 6),
                    font=font, fill=fore, tags=tag)
            elif not clean:
                canvas.create_text(
                    x0 + 3, y1 - 3, anchor="sw",
                    text=self._clip_single(
                        f"{ctl['name']} {cls}", font, x1 - x0 - 6),
                    font=("Microsoft JhengHei UI", -10),
                    fill="#606060", tags=tag)
        else:
            canvas.create_rectangle(
                x0, y0, x1, y1, fill=back or "#c0c0c0",
                outline="#808080",
                dash=() if clean else (4, 2), tags=tag)''')

open(p, "w", encoding="utf-8").write(s)
print("gui draw patched")
