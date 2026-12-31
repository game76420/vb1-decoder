#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v38D patch 套用器: 對 pkg_after 雙檔做相同編輯 (decoder/GUI 共用段)。
每項替換須恰命中一次, 否則中止。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
FILES = [os.path.join(HERE, "pkg_after", "vb1_decoder.py"),
         os.path.join(HERE, "pkg_after", "vb1_gui.py")]

EDITS = []

# 1) 解析器新 型別: f32/bytearr/picarr/i32pair/fixed510/formscale
EDITS.append((
    """            elif typ == "pic":
                ln = struct.unpack_from("<i", stream, pos)[0]
                pos += 4
                val = ("pic", ln)
                if ln > 0:
                    pos += ln
""",
    """            elif typ == "pic":
                ln = struct.unpack_from("<i", stream, pos)[0]
                pos += 4
                val = ("pic", ln)
                if ln > 0:
                    pos += ln
            elif typ == "f32":
                # 第三十八輪 D：Single 槽 (MODEL type7; vsPrinter
                # FontSize15/CSFORM/CSPict VirtualWidth 等, 舊以
                # i32 走鏈值為位元垃圾)
                val = round(struct.unpack_from(
                    "<f", stream, pos)[0], 6)
                pos += 4
            elif typ == "bytearr":
                # 第三十八輪 D：陣列槽序列化 i32 位元組數+資料
                # (MhSpread RowHeight30/ColumnWidth31/CellBack
                # Color43/CellForeColor45/CellAlignment74、
                # MHChart XLabel30/YLabel38/LLabel42/
                # DataFillColor65、MhTool StateTool36..Group39;
                # MODEL 陣列/逐格槽, probe17 整鏈走完)
                ln = struct.unpack_from("<i", stream, pos)[0]
                pos += 4
                if ln < 0 or pos + ln > len(stream):
                    return _ret(False, "bytearr-overrun %d" % pid)
                val = ("bytearr", ln)
                pos += ln
            elif typ == "picarr":
                # 第三十八輪 D：MhTool PictureUp32/Down33/
                # Disabled34 為 Rows*Cols 張圖串接 (每張 i32
                # 長度+DIB; Typefacial 2 例 6/7 張整鏈走完,
                # 舊 pic 只讀首張後 unknown prop128/64)
                _cnt = (props.get(15) or 1) * (props.get(16) or 1)
                _lens = []
                for _ in range(_cnt):
                    _ln = struct.unpack_from(
                        "<i", stream, pos)[0]
                    _lens.append(_ln)
                    pos += 4 + max(_ln, 0)
                val = ("picarr", _cnt, _lens)
            elif typ == "i32pair":
                # 第三十八輪 D：CommonDialog prop28 空名 Long
                # 槽實為設計圖示 Left/Top 兩 i32 (CMDIALOG.VBX
                # MODEL + LottoWin 串流整鏈走完)
                val = list(struct.unpack_from("<2i", stream, pos))
                pos += 8
            elif typ == "fixed510":
                # 第三十八輪 D：VBMsg MessageList12 固定
                # 255*u16 槽位區塊 (PrintSwitch 1 例: 前兩值
                # 22/165 與 MessageCount13=2 吻合, 其餘零;
                # 整鏈走完才採, 語意分級見報告)
                val = ("fixed510",)
                pos += 510
            elif typ == "formscale":
                # 第三十八輪 D：Form ScaleMode25=0 (User) 時
                # 後接 ScaleLeft/Top/Width/Height 四 f32 +
                # 旗標 18B (22 例整鏈走完才採; ScaleMode 非零
                # 無區塊, 92 支普查
                # ScaleMode0 22 例舊全 parse_fail)
                _mode = struct.unpack_from("<H", stream, pos)[0]
                pos += 2
                if _mode == 0:
                    _blk = 18
                    _scale = [round(struct.unpack_from(
                        "<f", stream, pos + 4 * _i)[0], 6)
                        for _i in range(4)]
                    val = [0] + _scale + [
                        stream[pos + _blk - 2:pos + _blk].hex()]
                    pos += _blk
                else:
                    val = _mode
"""))

# 2) 型別表 v38 區塊: 插在 v37 區塊後 (Mh3dCalendar 後段之後)
EDITS.append((
    """_fp_pt(["VBX:Mh3dCalendar"], [49, 52, 56, 60, 61, 62, 63], "u16")
_fp_pt(["VBX:Mh3dCalendar"], [40, 46, 54], "str")
""",
    """_fp_pt(["VBX:Mh3dCalendar"], [49, 52, 56, 60, 61, 62, 63], "u16")
_fp_pt(["VBX:Mh3dCalendar"], [40, 46, 54], "str")
# 第三十八輪 D：VBX 文法補齊/誤型修正 (隨包 VBX MODEL 靜態
# 解析 probe13/14.log + 串流整鏈 probe12/15/17.log; 樣本/VBX
# 只靜態不執行)。
# CurTimeCtl (QPRO.DLL MODEL): Back2/Fore3 common color、
# Left4 geom8、Visible8、FontName9 common font、Border14 enum。
_fp_pt(["VBX:CurTimeCtl"], [2, 3], "color")
_fp_pt(["VBX:CurTimeCtl"], [4], "geom8")
_fp_pt(["VBX:CurTimeCtl"], [9], "font")
_fp_pt(["VBX:CurTimeCtl"], [12], "u16")
_fp_pt(["VBX:CurTimeCtl"], [13, 14, 15, 18], "u8")
_fp_pt(["VBX:CurTimeCtl"], [16], "str")
_fp_pt(["VBX:CurTimeCtl"], [17], "bool")
# MhInput common-28=Text (LabStats 串流 1c 05 'Text3' 整鏈
# 走完; 舊 unknown prop28)。common-25 仍未解。
_fp_pt(["VBX:MhInput"], [28], "str")
# vsPrinter MODEL 誤型: Index4=u16 (舊 font 誤讀吞整段,
# vsPrinter[99] 假 parse_ok)、Tag11=str、FontName14/
# HdrFontName19=String (舊 font blob 誤讀使 FontSize/
# HdrFontSize 位元錯位)、FontSize15=Single。
_fp_pt(["VBX:vsPrinter"], [4], "u16")
_fp_pt(["VBX:vsPrinter"], [11, 14, 19], "str")
_fp_pt(["VBX:vsPrinter"], [15], "f32")
# VideoSoftAwk (GS.VBX MODEL): 2/3=std-37/38 i32、FS10=str
# (',' 分隔字元)、MatchQuotes20/FilterQuotes22=bool、
# ConvInfo25=vsblob11。
_fp_pt(["VBX:VideoSoftAwk"], [2, 3], "i32")
_fp_pt(["VBX:VideoSoftAwk"], [7, 8, 9, 10, 26], "str")
_fp_pt(["VBX:VideoSoftAwk"], [11, 12, 21], "u8")
_fp_pt(["VBX:VideoSoftAwk"], [20, 22], "bool")
_fp_pt(["VBX:VideoSoftAwk"], [25], "vsblob11")
# MhSpread (LABSTAT1.VBX MODEL): Back2 common color、Left4
# geom8、TabIndex16、Rows23..FixedCols26=u16、ScrollBars29、
# RowHeight30/ColumnWidth31/CellBackColor43/CellForeColor45/
# CellAlignment74=bytearr、Border39/Shadow40/Light41/
# Grid49/Fill56/Highlight75/CellFocus76=color、Caption85、
# Icon86=pic、BorderStyle79。
_fp_pt(["VBX:MhSpread"], [2, 3], "color")
_fp_pt(["VBX:MhSpread"], [4], "geom8")
_fp_pt(["VBX:MhSpread"], [8, 9], "u8")
_fp_pt(["VBX:MhSpread"], [10], "font")
_fp_pt(["VBX:MhSpread"], [16, 23, 24, 25, 26, 27, 28], "u16")
_fp_pt(["VBX:MhSpread"], [17], "bool")
_fp_pt(["VBX:MhSpread"], [22, 85], "str")
_fp_pt(["VBX:MhSpread"], [29, 42, 47, 48, 67, 79, 84], "u8")
_fp_pt(["VBX:MhSpread"], [30, 31, 43, 45, 74], "bytearr")
_fp_pt(["VBX:MhSpread"], [39, 40, 41, 49, 56, 75, 76], "color")
_fp_pt(["VBX:MhSpread"], [44, 86], "pic")
_fp_pt(["VBX:MhSpread"], [58, 70, 80, 81, 82, 83, 87, 88, 89],
       "bool")
_fp_pt(["VBX:MhSpread"], [59, 73], "u16")
# MHChart (LABSTAT3.VBX MODEL): Back2/Border3/Caption4/
# Fore14/Left16 geom8、XScale27/YScale31/LScale39=Single、
# XLabel30/YLabel38/LLabel42/DataFillColor65=bytearr、
# DataSide66/DataTop67/DataValue68 與 Lbl*71..87 陣列槽
# 串流為 i32 佔位值 (單一樣本整鏈走完, 語意未解明標)、
# Fill89/Text90/Grid91/Border92=color、Legend93。
_fp_pt(["VBX:MHChart"], [2, 14], "color")
_fp_pt(["VBX:MHChart"], [3, 7, 21], "u8")
_fp_pt(["VBX:MHChart"], [4], "str")
_fp_pt(["VBX:MHChart"], [10], "font")
_fp_pt(["VBX:MHChart"], [16], "geom8")
_fp_pt(["VBX:MHChart"], [22, 26], "bool")
_fp_pt(["VBX:MHChart"], [23, 34, 37, 46, 47, 48, 49], "u16")
_fp_pt(["VBX:MHChart"], [25, 28, 29, 35, 36, 40, 41, 43, 44, 45,
                        52, 63, 64, 88, 93], "u8")
_fp_pt(["VBX:MHChart"], [27, 31, 32, 39, 94, 95], "f32")
_fp_pt(["VBX:MHChart"], [30, 38, 42, 65], "bytearr")
_fp_pt(["VBX:MHChart"], [50, 62, 96], "pic")
_fp_pt(["VBX:MHChart"], [53, 54, 55, 57, 58, 59, 60, 61, 97],
       "bool")
_fp_pt(["VBX:MHChart"], list(range(66, 69)) + list(range(71, 88)),
       "i32")
_fp_pt(["VBX:MHChart"], [89, 90, 91, 92], "color")
# MhTool PictureUp/Down/Disabled=picarr、StateTool36/
# ToolEnabled37/Value38/Group39=bytearr (逐工具 u16 陣列)。
_fp_pt(["VBX:MhTool"], [32, 33, 34], "picarr")
_fp_pt(["VBX:MhTool"], [36, 37, 38, 39], "bytearr")
# VBMsg MessageList12=fixed510、MessageCount13=u16、
# PostDefault28=bool (舊 u16arr 只讀 22 值後 unknown prop0)。
_fp_pt(["VBX:VBMsg"], [12], "fixed510")
_fp_pt(["VBX:VBMsg"], [13], "u16")
_fp_pt(["VBX:VBMsg"], [28], "bool")
# CommonDialog (CMDIALOG.VBX MODEL): Filename3..InitDir9/
# 空名12/FontName15/空名27/HelpFile31/HelpKey34=str、
# Action7=enum、Color10、Flags11/FilterIndex13=i32、
# FontSize14/FromPage20..hDC25/MaxFileSize29/HelpCommand32/
# HelpContext33=u16、FontBold16..19/CancelError26/
# PrinterDefault35=bool、空名28=i32pair (設計圖示座標)。
_fp_pt(["VBX:CommonDialog"],
       [3, 4, 5, 6, 8, 9, 12, 15, 27, 30, 31, 34], "str")
_fp_pt(["VBX:CommonDialog"], [7], "u8")
_fp_pt(["VBX:CommonDialog"], [10], "color")
_fp_pt(["VBX:CommonDialog"], [11, 13], "i32")
_fp_pt(["VBX:CommonDialog"],
       [14, 20, 21, 22, 23, 24, 25, 29, 32, 33], "u16")
_fp_pt(["VBX:CommonDialog"], [16, 17, 18, 19, 35], "bool")
_fp_pt(["VBX:CommonDialog"], [28], "i32pair")
# CSFORM/CSPict MODEL 誤型: Single 槽改 f32、BackGround
# Brush=pic、FormWidth18/FormHeight19=u16、DropFile=str、
# BitmapHeight/Width=f32、hInstance/CustomCursor/
# ControlCursor/FormCursor=u16 (舊 pic/i32 誤型)。
_fp_pt(["VBX:CSFORM"], list(range(9, 17)) + [21, 22], "f32")
_fp_pt(["VBX:CSFORM"], [17], "pic")
_fp_pt(["VBX:CSFORM"], [18, 19, 23, 24, 25, 26, 28], "u16")
_fp_pt(["VBX:CSPict"], list(range(8, 16)) + [20, 21], "f32")
_fp_pt(["VBX:CSPict"], [16], "pic")
_fp_pt(["VBX:CSPict"], [19], "str")
_fp_pt(["VBX:CSPict"], [22, 23, 24, 25], "u16")
# Form ScaleMode25=formscale (0 時後接 scale 區塊)。
_fp_pt(["Form"], [25], "formscale")
_fp_pt(["Form"], [96], "u8")  # MapDraw Plotter 串流整鏈
"""))

for path in FILES:
    src = open(path, encoding="utf-8").read()
    for i, (old, new) in enumerate(EDITS):
        n = src.count(old)
        if n != 1:
            print(path, "edit", i, "count", n)
            sys.exit(1)
        src = src.replace(old, new)
    open(path, "w", encoding="utf-8").write(src)
    print(path, "ok", len(src))
