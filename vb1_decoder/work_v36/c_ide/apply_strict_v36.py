#!/usr/bin/env python3
"""strict_checker v35->v36 套用 (可重跑於 v35 副本)。"""
import os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(HERE, "..", "..", "work_v35/c_ide/strict_checker_v35.py")
dst = os.path.join(HERE, "strict_checker_v36.py")
shutil.copyfile(src, dst)
s = open(dst, encoding="utf-8").read()

def rep(old, new):
    global s
    assert s.count(old) == 1, old[:70]
    s = s.replace(old, new)

rep('"""匯出專案嚴格結構檢查器（v35-C 版，159 種',
    '"""匯出專案嚴格結構檢查器（v36-C 版，163 種：v36 擴項 '
    'BorderStyle 內建 0-1（Label/TextBox/PictureBox/Image 等公開值域；'
    '匯出稽核 3,705 例全 0/1）、LinkMode 0-3、CheckBox/OptionButton '
    'Value -1..2（VBX SSCheck/SSOption 255 不查）、Interval/MaxLength/'
    'DrawWidth/BorderWidth/Columns/HelpContextID 非負；修正保留字表過嚴'
    '（Text/Option 原版 VB2 控制項名+事件程序證據：WMORTPRO TextBox 陣列 '
    'Text(0-4)+Text_Change、KICKSTAR Menu Option，移除保留字判定，'
    '其餘屬性名保留待證據）與 dup_name_has_index 誤計根表單名'
    '（DISKERS Form Progress+Label Progress 原版值；根名只排除一筆，'
    'frm_dup_name_index_valid 同步修正全排除同名控制項之 bug）。'
    'TabIndex 容器語意假設（VBX 面板透明）試算否證：256 支舊口徑 '
    '21 檔/27 組、新口徑 23 檔/29 組，維持直接父層口徑。IDE 實開未測。\n'
    '（v35-C 版，159 種')

rep('_RESERVED=set("Type Name Caption Text Value Count Left Top "  # Index 除外: BLINC 原版 Menu 名 Index 證據\n'
    '    "Width Height Enabled Visible Tag Parent Object Sub Function End "\n'
    '    "If Then Else For Next While Do Loop Select Case Dim As String "\n'
    '    "Integer Long Boolean Variant Const Public Private Static "\n'
    '    "Declare Option Explicit Attribute Begin".split())',
    '# Index/Text/Option 除外: 原版控制項名證據 (BLINC Menu Index、\n'
    '# WMORTPRO TextBox 陣列 Text+Text_Change、KICKSTAR Menu Option;\n'
    '# v36-C 256 支匯出普查保留字名命中僅此三詞)。其餘屬性名\n'
    '# (Name/Caption/Value/...) 無原版證據, 保守保留待證據。\n'
    '_RESERVED=set("Type Name Caption Value Count Left Top "\n'
    '    "Width Height Enabled Visible Tag Parent Object Sub Function End "\n'
    '    "If Then Else For Next While Do Loop Select Case Dim As String "\n'
    '    "Integer Long Boolean Variant Const Public Private Static "\n'
    '    "Declare Explicit Attribute Begin".split())')

# 新欄位檢查: 接在 frm_enum_value_range 之後
rep('''                if _rng and re.fullmatch(r"-?\\d+",_v0):
                    chk("frm_enum_value_range",
                        _rng[0]<=int(_v0)<=_rng[1],
                        f"{fname} {_cls}.{prop}={_v0}")''',
    '''                if _rng and re.fullmatch(r"-?\\d+",_v0):
                    chk("frm_enum_value_range",
                        _rng[0]<=int(_v0)<=_rng[1],
                        f"{fname} {_cls}.{prop}={_v0}")
                # v36-C: 逐欄值域對照公開規格 (內建類別限定,
                # VBX 自訂類別不查: SSCheck/SSOption Value 255、
                # SSPanel BorderWidth 0 等原版值不誤抓)
                if _builtin and re.fullmatch(r"-?\\d+",_v0):
                    _iv=int(_v0)
                    if prop=="BorderStyle" and _cls.rsplit(".",1)[-1] in (
                            "Label","TextBox","PictureBox","Image",
                            "Frame","ListBox","ComboBox","DirListBox",
                            "DriveListBox","FileListBox","Data","OLE"):
                        chk("frm_borderstyle_range",_iv in (0,1),
                            f"{fname} {_cls}.BorderStyle={_v0}")
                    if prop=="LinkMode":
                        chk("frm_linkmode_range",0<=_iv<=3,
                            f"{fname} {_cls}.LinkMode={_v0}")
                    if prop=="Value" and _cls.rsplit(".",1)[-1] in (
                            "CheckBox","OptionButton"):
                        chk("frm_value_range",-1<=_iv<=2,
                            f"{fname} {_cls}.Value={_v0}")
                    if prop in ("Interval","MaxLength","DrawWidth",
                                "BorderWidth","Columns","HelpContextID"):
                        chk("frm_nonnegative_prop",_iv>=0,
                            f"{fname} {_cls}.{prop}={_v0}")''')

# dup 檢查: 根表單名只排除一筆
rep('''        _by={}
        for _nm,_cl,_ix in nodes:
            if root and _nm==root[1].lower(): continue
            _by.setdefault(_nm,[]).append((_cl,_ix))''',
    '''        _by={}
        _root_skipped=False
        for _nm,_cl,_ix in nodes:
            # v36-C: 只排除根表單本身一筆; 與表單同名之控制項
            # (DISKERS Label Progress) 仍入同名統計, 不全排除
            if root and not _root_skipped and _nm==root[1].lower() \\
                    and _cl==root[0]:
                _root_skipped=True; continue
            _by.setdefault(_nm,[]).append((_cl,_ix))''')

rep('''        for nm,clss in names.items():
            if len(clss)>1:
                idx_lines=len(re.findall(r"(?m)^\\s*Index\\s*=",text))
                chk("dup_name_has_index",idx_lines>=1,f"{fname} dup {nm} x{len(clss)} no Index")''',
    '''        for nm,clss in names.items():
            # v36-C: 根表單名不計入控制項同名 (DISKERS Form/Label
            # 同名 Progress 為原版值, 非控制項陣列缺 Index)
            _cnt=len(clss)-(1 if root and nm==root[1].lower() else 0)
            if _cnt>1:
                idx_lines=len(re.findall(r"(?m)^\\s*Index\\s*=",text))
                chk("dup_name_has_index",idx_lines>=1,f"{fname} dup {nm} x{_cnt} no Index")''')

open(dst, "w", encoding="utf-8").write(s)
print("strict_checker_v36 written", len(s))
