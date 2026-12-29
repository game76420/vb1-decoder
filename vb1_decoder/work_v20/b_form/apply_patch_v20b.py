#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第二十輪 B 路副本 patch：套用到 decoder_v20.py/gui_v20.py（不改主程式）。
共用 _fp_* 段修改對兩檔逐字相同；GUI 專屬修改只套 gui。"""
import os,sys
HERE=os.path.dirname(os.path.abspath(__file__))
DEC=os.path.join(HERE,'decoder_v20.py');GUI=os.path.join(HERE,'gui_v20.py')

SHARED=[
# 1. Form prop43 u8（推定）
("""_fp_pt(["Form"], [42], "u8")""",
 """_fp_pt(["Form"], [42], "u8")
# 第二十輪 B：Form prop43 u8（推定；WinCraps aboutfrm 零控制項
# 表單 head 尾 2a00 2b00 ff04，2b 後接 00 且其後恰為結束標記，
# 型別比照相鄰 prop42/46 u8，語意未解不指派欄位）
_fp_pt(["Form"], [43], "u8")"""),
# 2. EV 型別 u8
("""_fp_pt(["VBX:Mh3dButn"], [28], "bool")  # MODEL MultiLine（恆255候選定名）""",
 """_fp_pt(["VBX:Mh3dButn"], [28], "bool")  # MODEL MultiLine（恆255候選定名）
# 第二十輪 B：長尾 VBX MODEL Enabled/Visible 槽型別 u8（證據見
# _FP_EV_MAP 第二十輪註解；stored 值語料盤點見 work_v20/b_form）
_fp_pt(["VBX:vsPrinter"], [9, 12], "u8")
_fp_pt(["VBX:MhTool"], [7, 8], "u8")
_fp_pt(["VBX:MhCommand"], [8, 9], "u8")
_fp_pt(["VBX:MhState"], [6, 7], "u8")
_fp_pt(["VBX:Mh3dCalendar"], [6, 22], "u8")
_fp_pt(["VBX:SSFile", "VBX:SSDir"], [10, 11], "u8")
_fp_pt(["VBX:SSDrive"], [9, 10], "u8")
_fp_pt(["VBX:ImageMan"], [7, 17], "u8")
_fp_pt(["VBX:CurTimeCtl"], [8], "u8")
_fp_pt(["VBX:StatusBar"], [7], "u8")
_fp_pt(["VBX:MhSpread"], [8, 9], "u8")
_fp_pt(["VBX:MhFileList"], [6, 7], "u8")
_fp_pt(["VBX:MHChart"], [7, 21], "u8")
_fp_pt(["VBX:csPicture"], [22, 25], "u8")
_fp_pt(["VBX:VBMailslots"], [3], "u8")"""),
# 3. EV map 擴充
("""    "VBX:VideoSoftIndexTab": (22, 7), "VBX:MDIChild": (11, 8),
    "VBX:MhInput": (5, 32),
}""",
 """    "VBX:VideoSoftIndexTab": (22, 7), "VBX:MDIChild": (11, 8),
    "VBX:MhInput": (5, 32),
    # 第二十輪 B：長尾類別 MODEL pprops 補齊。vsPrinter/MhTool/
    # MhCommand/MhState/Mh3dCalendar/SSFile/SSDir/SSDrive/ImageMan
    # 為第十九輪 MODEL 盤點已得但未入表者；CurTimeCtl（QPRO.DLL，
    # Visible 8 無 Enabled）/StatusBar（STATUS.DLL，Visible 7 無
    # Enabled）/ClfFld100（field100.dll，無 EV）為 .dll 內 MODEL
    # （第十九輪盤點只走 *.vbx 而漏）；MhSpread(8,9)/MhFileList
    # (6,7)/MHChart(7,21)/csPicture(22,25) 為 finder 因 PROPINFO
    # 名稱驗證過嚴（名稱為空白/子字串）漏檢、手動解析 pprops
    # 定案；VBMailslots Enabled 3 無 Visible。TxtWnd 語料無 VBX
    # 檔，維持未解不入表。
    "VBX:vsPrinter": (12, 9), "VBX:MhTool": (7, 8),
    "VBX:MhCommand": (8, 9), "VBX:MhState": (6, 7),
    "VBX:Mh3dCalendar": (6, 22), "VBX:SSFile": (10, 11),
    "VBX:SSDir": (10, 11), "VBX:SSDrive": (9, 10),
    "VBX:ImageMan": (17, 7), "VBX:CurTimeCtl": (None, 8),
    "VBX:StatusBar": (None, 7), "VBX:MhSpread": (8, 9),
    "VBX:MhFileList": (6, 7), "VBX:MHChart": (7, 21),
    "VBX:csPicture": (22, 25), "VBX:VBMailslots": (3, None),
}"""),
# 4. NO_PROP 擴充
("""_FP_EV_NO_PROP = {"VBX:PictureClip", "VBX:CSFORM", "VBX:vsInForm"}""",
 """# 第二十輪 B 補：CommonDialog（CMDIALOG.VBX 三變體 MODEL
# 36-38 props 皆無 -10/-11，finder 因 PROPINFO 名稱指向字串
# 中段漏檢）、ClfFld100（field100.dll MODEL 14 props 無 EV）、
# MsgBlaster/SSMenu/VBAScroll/VBMsg/Init/CSPict/VideoSoftAwk
# （MODEL pprops 無 -10/-11）皆為 MODEL 證實無此屬性，非未解。
_FP_EV_NO_PROP = {"VBX:PictureClip", "VBX:CSFORM", "VBX:vsInForm",
                  "VBX:CommonDialog", "VBX:ClfFld100",
                  "VBX:MsgBlaster", "VBX:SSMenu",
                  "VBX:VBAScroll", "VBX:VBMsg", "VBX:Init",
                  "VBX:CSPict", "VBX:VideoSoftAwk"}"""),
# 5. EV None 來源文字 + NO_PROP confidence 不適用
("""            if _pid is None:
                out[_field + "_source"] = (
                    f"此類別無 {_label} 屬性（runtime 屬性表）")""",
 """            if _pid is None:
                conf[_field] = "不適用"
                out[_field + "_source"] = (
                    f"此類別無 {_label} 屬性"
                    + ("（VBX MODEL pprops 盤點）"
                       if cls.startswith("VBX:")
                       else "（runtime 屬性表）"))"""),
("""    if cls in _FP_EV_NO_PROP:
        for _field in ("enabled", "visible"):
            out[_field + "_source"] = (
                "MODEL 無此屬性（VBX MODEL pprops 盤點）")""",
 """    if cls in _FP_EV_NO_PROP:
        for _field in ("enabled", "visible"):
            conf[_field] = "不適用"
            out[_field + "_source"] = (
                "MODEL 無此屬性（VBX MODEL pprops 盤點）")"""),
# 6. 零控制項表單：seq complete 允許零 mark + head-only 判定
("""    if start is None:
        return [], head_start, False""",
 """    if start is None:
        # 第二十輪 B：零控制項表單（JREABOUT/aboutfrm/CSChange
        # Form1）head 屬性串流恰填滿 area、尾為 FF 04 <u32>
        # 結束標記（零 mark：無控制項可彈出）。head 循序解析
        # 恰走到結束標記前才認 complete，不硬套掃描失敗表單。
        if area_end - 6 >= head_start and \\
                blob[area_end - 6:area_end - 4] == b"\\xff\\x04":
            _hp, _hok, _herr = _fp_parse_props(
                blob[head_start:area_end - 6], "Form")
            if _hok:
                return [], area_end - 6, True
        return [], head_start, False"""),
("""    tail = blob[i:area_end]
    complete = (tail == b"" or (
        len(tail) >= 7 and tail[0] == 0xFF and tail[-5] == 4
        and all(b in (2, 3) for b in tail[1:-5])))""",
 """    tail = blob[i:area_end]
    # 結束標記 FF (02|03)* 04 <u32>（第二十輪 B：零 mark 為
    # 零控制項表單形，225 張有 mark、3 張零 mark 全語料吻合）
    complete = (tail == b"" or (
        len(tail) >= 6 and tail[0] == 0xFF and tail[-5] == 4
        and all(b in (2, 3) for b in tail[1:-5])))"""),
# 7. parse_vb1_form 零控制項分支 + head_end
("""    records, seq_end, complete = _fp_vb1_seq_records(
        blob, area_end, geometry, 15 + ln)
    controls = []
    tree_source = "record-tree（ff mark 序列，第十九輪）"
    if records and complete:""",
 """    records, seq_end, complete = _fp_vb1_seq_records(
        blob, area_end, geometry, 15 + ln)
    controls = []
    tree_source = "record-tree（ff mark 序列，第十九輪）"
    _zero_controls = complete and not records
    if _zero_controls:
        # 第二十輪 B：設計時零控制項（head+Picture/Icon+FF04
        # 結束標記）；模組符號中的 Command1_Click 等為孤兒程序
        # （控制項記錄不存在於 blob，不捏造控制項）
        tree_source = ("record-tree（零控制項，FF04 結束標記，"
                       "第二十輪）")
    if complete:"""),
("""    _head_end = min([c["record_off"] for c in controls
                     if c["record_off"] > 15 + ln] or [area_end])""",
 """    _head_end = min([c["record_off"] for c in controls
                     if c["record_off"] > 15 + ln]
                    or [seq_end if _zero_controls else area_end])"""),
]

GUI_ONLY=[
# 8. 隱藏祖先：clean 模式子孫跟隨隱藏 + 停用祖先灰字旗標
("""        max_x, max_y = ox + win_w, client_y + win_h
        _staging = _hidden = 0
        for ctl in form["controls"]:
            if not ctl.get("geometry"):
                continue
            _app = ctl.get("appearance") or {}
            if clean and _app.get("visible") is False:
                _hidden += 1
                continue
            if clean and ctl.get("outside_form_full"):
                _staging += 1
                continue""",
 """        max_x, max_y = ox + win_w, client_y + win_h
        _staging = _hidden = 0
        # 第二十輪 B：Visible=False 容器子孫跟隨隱藏（runtime
        # 行為；舊版只隱藏本體，FontMonster 隱藏頁/FS picHidden
        # 子項全疊繪，285 個子孫涉及 1,128 對假重疊）。祖先鏈
        # 以 parent_pos 為準（form_preview_data 已重建）。
        _ctls = form["controls"]
        _hidden_anc = set()
        _disabled_anc = set()
        for _i, _c in enumerate(_ctls):
            _p = _c.get("parent_pos")
            _seen = set()
            while _p is not None and 0 <= _p < len(_ctls) \\
                    and _p not in _seen:
                _seen.add(_p)
                _pa = _ctls[_p].get("appearance") or {}
                if _pa.get("visible") is False:
                    _hidden_anc.add(_i)
                if _pa.get("enabled") is False:
                    _disabled_anc.add(_i)
                _p = _ctls[_p].get("parent_pos")
        self._preview_disabled_anc = _disabled_anc
        for _ci, ctl in enumerate(form["controls"]):
            if not ctl.get("geometry"):
                continue
            _app = ctl.get("appearance") or {}
            if clean and (_app.get("visible") is False
                          or _ci in _hidden_anc):
                _hidden += 1
                continue
            if clean and ctl.get("outside_form_full"):
                _staging += 1
                continue"""),
# 9. 停用祖先灰字（_draw_control 需知道 index：以 id 對映）
("""        self._preview_disabled_anc = _disabled_anc""",
 """        self._preview_disabled_anc = {
            id(_ctls[_i]) for _i in _disabled_anc}"""),
("""        if app.get("enabled") is False:
            fore = "#808080\"""",
 """        if app.get("enabled") is False or id(ctl) in getattr(
                self, "_preview_disabled_anc", ()):
            # 第二十輪 B：Enabled=False 容器子孫同灰（94 個）
            fore = "#808080\""""),
# 10. SSCheck/SSOption 裁切
("""            canvas.create_text(x0 + box + 4, (y0 + y1) / 2, anchor="w",
                               text=label, font=font, fill=fore, tags=tag)
        elif cls == "VBX:MhCardDeck":""",
 """            canvas.create_text(
                x0 + box + 4, (y0 + y1) / 2, anchor="w",
                # 第二十輪 B：比照 CheckBox 單行裁切（舊版不裁，
                # DBLMATCH/NEDWORLD 5 例文字溢出框外）
                text=self._clip_single(label, font,
                                       x1 - x0 - box - 6),
                font=font, fill=fore, tags=tag)
        elif cls == "VBX:MhCardDeck":"""),
# 11. SSFrame caption 裁切
("""                canvas.create_text(x0 + 8, y0 + 6, anchor="w",
                                   text=caption, font=font, fill=fore,
                                   tags=tag)""",
 """                canvas.create_text(
                    x0 + 8, y0 + 6, anchor="w",
                    text=self._clip_single(caption, font,
                                           x1 - x0 - 16),
                    font=font, fill=fore, tags=tag)"""),
]

def apply(path,patches,label):
    text=open(path,encoding='utf-8').read()
    for old,new in patches:
        n=text.count(old)
        if n!=1:
            print(f'FAIL {label} count={n} for: {old[:80]!r}');sys.exit(1)
        text=text.replace(old,new)
    open(path,'w',encoding='utf-8').write(text)
    print(label,'applied',len(patches),'patches')

if __name__=='__main__':
    apply(DEC,SHARED,'decoder_v20')
    apply(GUI,SHARED+GUI_ONLY,'gui_v20')
