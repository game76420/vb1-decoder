#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v41E synthetic: VB4 propmap 證實分級/預設/Appearance/EV 更正。"""
import sys
sys.path.insert(0, 'pkg_after')
import vb1_decoder as D
PASS = FAIL = 0
def ck(name, cond):
    global PASS, FAIL
    if cond: PASS += 1; print('PASS', name)
    else: FAIL += 1; print('FAIL', name)
# VB4 Label: Back/Fore 缺存 -> btnface/btntext 預設證實
app = D._fp_appearance_from_props({}, 'Label', True, None, vb4=True)
ck('vb4 label back default btnface',
   app['back_color_default_raw'] == 0x8000000F - 0x100000000
   or app['back_color_default_raw'] == 0x8000000F)
ck('vb4 label back conf', app['confidence']['back_color'] == '預設證實')
ck('vb4 label fore default btntext',
   (app['fore_color_default_raw'] & 0xFFFFFFFF) == 0x80000012)
ck('vb4 label appearance default 1',
   app['appearance_style_default'] == 1
   and app['confidence']['appearance_style'] == '預設證實')
# VB4 Label Appearance stored 0
app = D._fp_appearance_from_props({39: 0, 3: 0xFF}, 'Label', True, None, vb4=True)
ck('vb4 appearance flat stored', app['appearance_style'] == 0
   and app['confidence']['appearance_style'] == '證實')
ck('vb4 back stored proven', app['confidence']['back_color'] == '證實'
   and app['back_color'] == '#ff0000')
# VB4 TextBox: window 預設 (非 btnface)
app = D._fp_appearance_from_props({}, 'TextBox', True, None, vb4=True)
ck('vb4 textbox back window',
   (app['back_color_default_raw'] & 0xFFFFFFFF) == 0x80000005)
ck('vb4 textbox border default 1 proven',
   app['border_style_default'] == 1
   and app['confidence']['border_style'] == '預設證實')
# VB1-3 Label: window 預設不變, appearance 不適用
app = D._fp_appearance_from_props({}, 'Label', True, None)
ck('vb123 label back window',
   (app['back_color_default_raw'] & 0xFFFFFFFF) == 0x80000005)
ck('vb123 appearance n/a',
   app['confidence']['appearance_style'] == '不適用')
# EV 更正 Dir/Drive/File (8,9)
for cls in ('DirListBox', 'DriveListBox', 'FileListBox'):
    app = D._fp_appearance_from_props({9: 0}, cls, True, None)
    ck(f'{cls} pid9=Visible False', app['visible'] is False
       and app['enabled'] is True)
    app = D._fp_appearance_from_props({8: 0}, cls, True, None)
    ck(f'{cls} pid8=Enabled False', app['enabled'] is False
       and app['visible'] is True)
# VB4 prop names
ck('propname Label39', D._vb4_prop_name('Label', 39) == 'Appearance')
ck('propname Combo38', D._vb4_prop_name('ComboBox', 38) == 'Font')
ck('propname Picture99 none', D._vb4_prop_name('PictureBox', 99) is None)
ck('font pid combo/data', D._VB4_FONT_PIDS['ComboBox'] == {38}
   and D._VB4_FONT_PIDS['Data'] == {33})
# VB4 Form appearance/back
app = D._fp_appearance_from_props({}, 'Form', True, None, vb4=True)
ck('vb4 form back btnface',
   (app['back_color_default_raw'] & 0xFFFFFFFF) == 0x8000000F)
ck('vb4 form border default 2', app['border_style_default'] == 2)
print(f'{PASS} PASS / {FAIL} FAIL')
sys.exit(1 if FAIL else 0)
