#!/usr/bin/env python3
"""v23-E patch 套用（副本 vb1_decoder.py）。每處 assert 唯一。"""
import os
HERE=os.path.dirname(os.path.abspath(__file__)); p=os.path.join(HERE,"vb1_decoder.py")
s=open(p,encoding="utf-8").read()
def rep(old,new):
    global s
    assert s.count(old)==1,(old[:80],s.count(old)); s=s.replace(old,new)

# 1) 記錄鏈：名稱長度欄（exe=0，散裝 IDE 存檔=控制項真名）
rep("""        recs.append(dict(off=i, mark=mark, sub=sub, total=total, index=idx,
                         flag=flag, array_index=arr, pops_before=_pops,
                         parent_pos=_parent, depth=_depth,
                         stream=blob[i + hdr:i + total]))""",
"""        # 第二十三輪 E（真散裝 .FRM 驗證，AllTheTime302 ATTABOUT/
        # ATTSET 與同程式 exe blob 逐記錄對照）：header 末 byte 為
        # 名稱長度，exe 內恆 0（名稱在名稱 RCDATA），散裝 IDE 存檔
        # 為控制項真名長度、名稱緊接 header 後、串流在其後。
        # hdr 7：+6=name_len；hdr 9（陣列）：+6=arr,+7=0,+8=name_len。
        name_len = blob[i + hdr - 1] if i + hdr <= actual else 0
        rec_name = None
        stream_off = i + hdr
        if name_len and stream_off + name_len <= i + total:
            raw_name = blob[stream_off:stream_off + name_len]
            if _fp_printable(raw_name):
                rec_name = raw_name.decode("latin1")
                stream_off += name_len
            else:
                name_len = 0
        recs.append(dict(off=i, mark=mark, sub=sub, total=total, index=idx,
                         flag=flag, array_index=arr, pops_before=_pops,
                         parent_pos=_parent, depth=_depth, name=rec_name,
                         stream=blob[stream_off:i + total]))""")

# 2) convert_binary_frm：表單名長度欄 + 控制項真名 + 碼段揭露
rep("""        recs, _a, _s, _act, _e = _fp_parse_vb23_record_list(data)
        head_cap, head_geom = _fp_parse_form_head(data[15:])
        appearance = _fp_appearance(data[15:_s], "Form")""",
"""        recs, _a, _s, _act, _e = _fp_parse_vb23_record_list(data)
        # 第二十三輪 E：表單名長度欄在 +14（exe 內 0、散裝檔為表單
        # 真名，屬性串流在其後）；舊版固定 data[15:] 使真散裝檔
        # 屬性全失（實測 0/0、控制項全 UnknownClass）。
        _name_len = data[14] if len(data) > 14 else 0
        _form_name = None
        _head_off = 15
        if _name_len and 15 + _name_len <= len(data) and \\
                _fp_printable(data[15:15 + _name_len]):
            _form_name = data[15:15 + _name_len].decode("latin1")
            _head_off = 15 + _name_len
        head_cap, head_geom = _fp_parse_form_head(data[_head_off:])
        appearance = _fp_appearance(data[_head_off:_s], "Form")""")
rep("""            controls.append({
                "index": rec["index"], "name": None,""",
"""            controls.append({
                "index": rec["index"], "name": rec.get("name"),""")
rep("""        form = {"name": link_topic if isinstance(link_topic, str)
                and link_topic else None,
                "caption": head_cap, "geometry": head_geom,
                "appearance": appearance,
                "pictures": _exp_stream_pictures(
                    data[15:_s], "Form",
                    [_fp_picture_meta(p, with_payload=True)
                     for p in _fp_parse_form_head_pictures(data[15:])]),
                "controls": controls, "rcdata_id": None,
                "source": "散裝二進位 FRM（無名稱清單，控制項名生成）"}""",
"""        form = {"name": _form_name or (link_topic
                if isinstance(link_topic, str) and link_topic else None),
                "caption": head_cap, "geometry": head_geom,
                "appearance": appearance,
                "pictures": _exp_stream_pictures(
                    data[_head_off:_s], "Form",
                    [_fp_picture_meta(p, with_payload=True)
                     for p in _fp_parse_form_head_pictures(data[_head_off:])]),
                "controls": controls, "rcdata_id": None,
                "code_tail_bytes": max(0, len(data) - _act),
                "source": "散裝二進位 FRM（IDE 存檔，含表單/控制項真名）"
                if _form_name else
                "散裝二進位 FRM（無名稱清單，控制項名生成）"}""")
rep("""                 "- 無程式碼段：表單 blob 僅設計資料，事件程序不在"
                 "散裝表單內。\\n"
                 "- FRX 為原始 payload 串接，IDE 載入未實測。\\n\"""",
"""                 + (("- 設計段後另有 %d bytes 模組段（程序/符號，"
                     "本轉換未解碼、未遺失原檔）。\\n"
                     % form.get("code_tail_bytes", 0))
                    if form.get("code_tail_bytes") else
                    "- 無程式碼段：表單 blob 僅設計資料。\\n")
                 + "- FRX 為原始 payload 串接，IDE 載入未實測。\\n\"""")

# 3) VB1 真 propmap（VBRUN100 靜態解析，probe_vb1_classes.py 證據）
vb1_table = """    # 第二十三輪 E：VB1 真 propmap，VBRUN100.DLL 類別表靜態解析
    # （segment 106 header+10 陣列，probe_vb1_classes.py；17 類全數
    # 命中）。舊版 VB1 借 VB2 表推定：名稱多同但 CtlName/FormName
    # 與表長不同（VB1 無 HelpContextID/WordWrap/Data* 等後加屬性，
    # Menu pid6=Separator）。Shape/Line/Image/MDIForm/Data 為
    # VB2+ 類別，VBRUN100 無此類別字串，不列。
    1: {
        'Form': ('Caption', 'FormName', 'hWnd', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'WindowState', 'MousePointer', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'hDC', 'CurrentX', 'CurrentY', 'ScaleLeft', 'ScaleTop', 'ScaleWidth', 'ScaleHeight', 'ScaleMode', 'FontTransparent', 'DrawStyle', 'DrawWidth', 'FillStyle', 'FillColor', 'DrawMode', 'AutoRedraw', 'Picture', 'BorderStyle', 'Icon', 'LinkTopic', 'LinkMode', 'MaxButton', 'MinButton', 'ControlBox', 'Image', ' ', ' ', ' ', ' ', 'Visible', 'Tag'),
        'PictureBox': ('CtlName', 'BackColor', 'Index', 'Picture', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'TabIndex', 'hDC', 'CurrentX', 'CurrentY', 'ScaleLeft', 'ScaleTop', 'ScaleWidth', 'ScaleHeight', 'ScaleMode', 'FontTransparent', 'DrawStyle', 'DrawWidth', 'FillStyle', 'FillColor', 'DrawMode', 'AutoRedraw', ' ', 'AutoSize', 'BorderStyle', 'LinkTopic', 'LinkItem', 'LinkMode', 'Image', 'Parent', 'DragMode', 'DragIcon', 'LinkTimeout', 'TabStop', 'Tag'),
        'Label': ('Caption', 'CtlName', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'TabIndex', 'BorderStyle', 'Alignment', 'LinkTopic', 'LinkItem', 'LinkMode', 'AutoSize', 'Parent', 'DragMode', 'DragIcon', 'LinkTimeout', 'Tag'),
        'Frame': ('Caption', 'CtlName', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'TabIndex', 'Parent', 'DragMode', 'DragIcon', 'Tag'),
        'CommandButton': ('Caption', 'CtlName', 'Index', 'BackColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'TabIndex', 'Value', 'Default', 'Cancel', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag'),
        'CheckBox': ('Caption', 'CtlName', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'FontName', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'FontSize', 'TabIndex', 'Value', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag'),
        'OptionButton': ('Caption', 'CtlName', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'TabIndex', 'Value', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag'),
        'ComboBox': ('CtlName', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'Text', 'FontName', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'FontSize', 'TabIndex', 'ListCount', 'ListIndex', 'List', 'Sorted', 'SelStart', 'SelLength', 'SelText', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag', 'Style'),
        'ListBox': ('CtlName', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'TabIndex', 'ListCount', 'ListIndex', 'List', 'Sorted', 'Text', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag'),
        'TextBox': ('CtlName', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'Text', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'TabIndex', 'BorderStyle', 'LinkTopic', 'LinkItem', 'LinkMode', 'MultiLine', 'ScrollBars', 'SelStart', 'SelLength', 'SelText', 'Parent', 'DragMode', 'DragIcon', 'LinkTimeout', 'TabStop', 'Tag'),
        'HScrollBar': ('CtlName', 'Index', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'TabIndex', 'Min', 'Max', 'SmallChange', 'LargeChange', 'Value', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag'),
        'VScrollBar': ('CtlName', 'Index', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'TabIndex', 'Min', 'Max', 'SmallChange', 'LargeChange', 'Value', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag'),
        'Timer': ('CtlName', 'Index', 'Enabled', 'Interval', 'Parent', 'Tag', ' '),
        'DriveListBox': ('CtlName', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'TabIndex', 'Drive', 'ListCount', 'ListIndex', 'List', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag'),
        'DirListBox': ('CtlName', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'TabIndex', 'Path', 'ListCount', 'ListIndex', 'List', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag'),
        'FileListBox': ('CtlName', 'Index', 'BackColor', 'ForeColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'TabIndex', 'Path', 'Pattern', 'FileName', 'Normal', 'ReadOnly', 'Archive', 'Hidden', 'System', 'ListCount', 'ListIndex', 'List', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'Parent', 'DragMode', 'DragIcon', 'TabStop', 'Tag'),
        'Menu': ('CtlName', 'Index', 'Visible', 'Caption', 'Checked', 'Enabled', 'Separator', ' ', ' ', 'Parent', 'Tag'),
    },
"""
rep("_EXP_PROP_NAMES = {\n    2: {", "_EXP_PROP_NAMES = {\n" + vb1_table + "    2: {")
rep('    table = _EXP_PROP_NAMES.get(2 if version == 1 else version, {})',
    '    table = _EXP_PROP_NAMES.get(version, {})')
rep('_EXP_RUNTIME_ONLY = {"Name", "hWnd", "hDC", "Parent", "Image",',
    '_EXP_RUNTIME_ONLY = {"Name", "CtlName", "FormName", "hWnd", "hDC",\n                     "Parent", "Image",')
open(p,"w",encoding="utf-8").write(s)
print("patched ok")
