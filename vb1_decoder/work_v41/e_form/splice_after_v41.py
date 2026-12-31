#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v41E 拼接收集: 只重收 EV 更正受影響 6 支 (Dir/File pid9=0),
其餘沿用 v40 rows_after (本輪 VB1-3 改動僅 EV map +
appearance_style 新欄位, 後者量測不讀; 全量 collect 另跑
rows_after_full.pkl 複核)。"""
import os, pickle, sys
sys.path.insert(0, 'pkg_after')
import vb1_gui as gui
ROOT = os.path.abspath('../..')
RT = {1: "work_v3/orig/vbrun100.dll", 2: "work_v6/runtime/VBRUN200.DLL",
      3: "work_v6/runtime/VBRUN300.DLL"}
AFFECTED = {'Filer', 'BBRRW', 'WINWIS', 'WindowsMailManager',
            'cBase', 'FontMonster'}
rows = pickle.load(open('../../work_v40/e_form/rows_after.pkl', 'rb'))
out = []
for r in rows:
    if r['sample'] not in AFFECTED:
        out.append(r); continue
    exe = os.path.join(ROOT, r['rel'])
    rep = gui.decode_file(exe, os.path.join(ROOT, RT[r['ver']]))
    forms = gui.form_preview_data(rep, exe)
    mods = [{"name": m.get("name"), "is_form": m.get("is_form"),
             "runtime_captions": m.get("runtime_captions")}
            for m in rep.get("modules") or []]
    for f in forms:
        for c in f["controls"]:
            for pic in c.get("pictures") or []:
                pic["payload_present"] = bool(pic.pop("payload", None))
        for pic in f.get("pictures") or []:
            pic["payload_present"] = bool(pic.pop("payload", None))
    nr = dict(r); nr['forms'] = forms; nr['modules'] = mods
    out.append(nr)
    print('recollected', r['sample'], len(forms),
          sum(len(f['controls']) for f in forms))
pickle.dump(out, open('rows_after_splice.pkl', 'wb'))
print('samples', len(out),
      'forms', sum(len(r['forms']) for r in out),
      'controls', sum(len(f['controls']) for r in out for f in r['forms']))
