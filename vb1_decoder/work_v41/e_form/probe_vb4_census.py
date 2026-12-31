#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v41E: appearance pid 對 VB4 propmap 驗證 + 11 支樣本普查。"""
import sys, json, collections, os
sys.path.insert(0, 'pkg_before')
import vb1_decoder as D, vb1_gui as G
pm = json.load(open('vb4_propmap.json'))['classes']
def pname(cls, pid):
    props = pm.get(cls, {}).get('props', [])
    return props[pid]['name'] if pid < len(props) else None
# 1) appearance maps vs propmap
checks = []
for field, (mp, tier) in D._FP_COLOR_MAP.items():
    want = {'back_color':'BackColor','fore_color':'ForeColor',
            'border_color':'BorderColor','fill_color':'FillColor'}[field]
    for cls, pid in mp.items():
        if cls in pm:
            checks.append((field, cls, pid, want, pname(cls, pid)))
for cls, (pid, tier) in D._FP_BORDER_MAP.items():
    if cls in pm:
        checks.append(('border', cls, pid, 'BorderStyle', pname(cls, pid)))
for cls, (pid, tier, d) in D._FP_ALIGN_MAP.items():
    if cls in pm:
        checks.append(('align', cls, pid, 'Alignment', pname(cls, pid)))
for cls, (e, v) in D._FP_EV_MAP.items():
    if cls in pm:
        if e is not None: checks.append(('enabled', cls, e, 'Enabled', pname(cls, e)))
        if v is not None: checks.append(('visible', cls, v, 'Visible', pname(cls, v)))
bad = [c for c in checks if c[3] != c[4]]
print('appearance pid checks', len(checks), 'mismatch', bad)
# tab_index pids in code
tab = {"CommandButton":17,"ListBox":17,"DriveListBox":11,"DirListBox":11,
 "FileListBox":11,"HScrollBar":9,"VScrollBar":9}
for cls in pm:
    pid = tab.get(cls, 18)
    print('tab', cls, pid, pname(cls, pid))
# font pids
for cls in pm:
    fps = [p['pid'] for p in pm[cls]['props'] if p['name'] == 'Font']
    app = [p['pid'] for p in pm[cls]['props'] if p['name'] == 'Appearance']
    print('font/appearance', cls, fps, app,
          'cur_font_pid', D._VB4_FONT_PIDS.get(cls))
# 2) sample census
SAMPLES = [
 ("QUOTEDAY","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/QUOTEDAY.EXE"),
 ("WORDADAY","work_v38/f_vb4/samples/WORD10_4_ZIP/unpacked/WORDADAY.EXE"),
 ("APHVB423","work_v38/f_vb4/samples/APHVB423_ZIP/unpacked/APHVB423.EXE"),
 ("RUMMY516","work_v38/f_vb4/samples/MRUMMY/unpacked/rummy516.EXE"),
 ("GINRUM16","work_v38/f_vb4/samples/GINRMM/unpacked/GINRUM16.EXE"),
 ("TDEMO40","work_v35/e_blind/samples/TREELIST_ZIP/extracted/TDEMO40.EXE"),
 ("T1VB416","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T1VB416.EXE"),
 ("T2VB416","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T2VB416.EXE"),
 ("fishoot","work_v37/e_blind/samples/fishoot/extracted/fishoot.exe"),
 ("ctltk16","work_v38/e_blind/samples/CTLTK16_ZIP/extracted/ctltk16.exe"),
 ("SETUP1","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/SETUP1.EXE")]
ROOT = '../..'
C = collections.Counter(); piduse = collections.Counter()
fonts = collections.Counter(); zband = collections.Counter()
overflow = collections.Counter()
for name, rel in SAMPLES:
    exe = os.path.join(ROOT, rel)
    rep = D.analyze(exe); forms = G.form_preview_data(rep, exe)
    for pf in forms:
        fg = pf.get('geometry')
        for c in pf.get('controls') or []:
            ze = (c.get('zorder_evidence') or {})
            zband[(ze.get('confidence'), ze.get('basis_band'))] += 1
            g = c.get('geometry_abs') or c.get('geometry')
            if g and fg:
                if g[0] < 0 or g[1] < 0 or g[0]+g[2] > fg[2] or g[1]+g[3] > fg[3]:
                    overflow['partial_or_full_outside'] += 1
                    if c.get('outside_form_full'): overflow['full'] += 1
                    else: overflow['partial'] += 1
    for f in rep['forms']:
        for c in f['control_records']:
            cls = c.get('class_guess') or ''
            app = c.get('appearance') or {}
            C[('parse_ok', cls, app.get('parse_ok'))] += 1
            if not app.get('parse_ok'):
                C[('parse_err', cls, str(app.get('error'))[:60])] += 1
            for pid in (app.get('props') or {}):
                piduse[(cls, int(pid), pname(cls, int(pid)))] += 1
            if c.get('font'):
                fonts[(c['font'].get('name'), c['font'].get('size'),
                       c['font'].get('weight'))] += 1
print('parse_ok by class')
for k in sorted(C):
    if k[0] == 'parse_ok': print(' ', k, C[k])
print('parse errors')
for k in sorted(C):
    if k[0] == 'parse_err': print(' ', k, C[k])
print('pid use (name None or pid>=30)')
for k in sorted(piduse):
    if k[2] is None or k[1] >= 30: print(' ', k, piduse[k])
print('fonts top', fonts.most_common(15))
print('z bands', zband)
print('overflow', overflow)
