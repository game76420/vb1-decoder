#!/usr/bin/env python3
import os
HERE=os.path.dirname(os.path.abspath(__file__))
p=os.path.join(HERE,'strict_checker_v35.py'); s=open(p,encoding='utf-8').read()
def rep(old,new,cnt=1):
    global s
    assert s.count(old)==cnt,(s.count(old),old[:80])
    s=s.replace(old,new)
rep('匯出專案嚴格結構檢查器（v34-C 版，157 種：',
    '匯出專案嚴格結構檢查器（v35-C 版，159 種：v35 擴項設計屬性 designer 對齊（真 designer FRM 62 檔 7,609 設計行 prop 補齊 16 欄+"=   "，逐行計）、內建類別列舉值域（VBX 自訂類別不查）、布林屬性擴列 KeyPreview/AutoRedraw/FontTransparent/MDIChild。IDE 實開未測。\n（v34-C 版，157 種：')
# boolean expand
rep('(Enabled|Visible|Checked|Underline|Italic|Strikethrough|AutoSize|WordWrap|MultiLine|Locked|TabStop|Cancel|Default|ClipControls|ControlBox|MaxButton|MinButton|Stretch|Sorted|WindowList|NegotiatePosition)',
    '(Enabled|Visible|Checked|Underline|Italic|Strikethrough|AutoSize|WordWrap|MultiLine|Locked|TabStop|Cancel|Default|ClipControls|ControlBox|MaxButton|MinButton|Stretch|Sorted|WindowList|NegotiatePosition|KeyPreview|AutoRedraw|FontTransparent|MDIChild)')
# alignment + enum range inside prop handling, after enum_prop_integer block
rep('''                if prop in _ENUM_PROPS:
                    chk("enum_prop_integer",
                        bool(re.fullmatch(r"-?\\d+",_v0)),
                        f"{fname} {prop}={_v0[:30]}")''',
'''                if prop in _ENUM_PROPS:
                    chk("enum_prop_integer",
                        bool(re.fullmatch(r"-?\\d+",_v0)),
                        f"{fname} {prop}={_v0[:30]}")
                # v35-C: 設計屬性 designer 對齊（逐行；prop<=16
                # 補齊 16 欄 + "=   "；>16 真檔無例不查）
                _am=re.match(r"^(\\s*)([A-Za-z_]\\w*)(\\s*)=(\\s*)",ln.rstrip("\\r"))
                if _am and len(prop)<=16:
                    chk("frm_design_prop_alignment",
                        len(_am.group(2))+len(_am.group(3))==16
                        and _am.group(4)=="   ",
                        f"{fname} {prop} alignment")
                # v35-C: 內建類別列舉值域（公開 VB 屬性值域；
                # VBX 自訂類別如 SSPanel Alignment 0-8、Gauge
                # Style 3 不查；Shape/Line BorderStyle 0-6）
                _cls=stack[-1][0] if stack else ""
                _builtin=_cls.startswith("VB.") or _cls in ("Form","MDIForm","PictureBox","Label","Frame","CheckBox","OptionButton","ComboBox","ListBox","TextBox","CommandButton","Timer","DriveListBox","DirListBox","FileListBox","Shape","Line","Image","Data","OLE","Menu","HScrollBar","VScrollBar")
                _rng=None
                if _builtin:
                    if prop=="BorderStyle":
                        _rng=(0,6) if _cls in ("Shape","VB.Shape","Line","VB.Line") else (0,5) if _cls in ("Form","VB.Form","MDIForm","VB.MDIForm") else None
                    elif prop=="Alignment" and _cls in ("Label","VB.Label","TextBox","VB.TextBox","CheckBox","VB.CheckBox","OptionButton","VB.OptionButton"):
                        _rng=(0,2)
                    elif prop=="Style" and _cls in ("ComboBox","VB.ComboBox"):
                        _rng=(0,2)
                    elif prop=="Style" and _cls in ("ListBox","VB.ListBox"):
                        _rng=(0,1)
                    else:
                        _rng={"ScaleMode":(0,7),"WindowState":(0,2),
                          "StartUpPosition":(0,3),"DrawMode":(1,16),
                          "DrawStyle":(0,6),"FillStyle":(0,7),
                          "Shape":(0,5),"ScrollBars":(0,3),
                          "DragMode":(0,1),"BackStyle":(0,1),
                          "Appearance":(0,1),"MultiSelect":(0,2),
                          "MousePointer":(0,15)}.get(prop)
                if _rng and re.fullmatch(r"-?\\d+",_v0):
                    chk("frm_enum_value_range",
                        _rng[0]<=int(_v0)<=_rng[1],
                        f"{fname} {_cls}.{prop}={_v0}")''')
open(p,'w',encoding='utf-8').write(s); print('strict ok')
