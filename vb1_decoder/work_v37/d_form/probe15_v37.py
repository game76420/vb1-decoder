#!/usr/bin/env python3
# v37 probe15: 目標樣本套用後整鏈驗證 (靜態)
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "pkg_after"))
import vb1_gui as gui
RT = {2: "work_v6/runtime/VBRUN200.DLL", 3: "work_v6/runtime/VBRUN300.DLL"}
TARGETS = [
    ("QDialer", "work_v15/blind/samples/QDLR207_ZIP/extracted/QDIALER.EXE", 3),
    ("LabStats", "work_v15/blind/samples/STATS20A_ZIP/extracted/LABSTATS.EXE", 3),
]
# VES/PrintSwitch/Typefacial 路徑由 collect plan 查
sys.path.insert(0, HERE)
sys.argv = ["collect", "pkg_after", "x.pkl"]
import collect_v37 as col
plan = {n: (r, v) for n, r, v, g in col.plan92()}
for name in ("VirtualElectronicScorebook", "PrintSwitch", "Typefacial",
             "SimpleLauncher", "GAPS"):
    if name in plan:
        TARGETS.append((name, plan[name][0], plan[name][1]))
WANT = {'VBX:MhInput', 'VBX:Mh3dCalendar', 'VBX:VBMsg',
        'VBX:VideoSoftIndexTab', 'VBX:vsPrinter', 'VBX:vsInForm',
        'VBX:MhTool', 'TextBox', 'Timer'}
for name, rel, ver in TARGETS:
    exe = os.path.join(ROOT, rel)
    rep = gui.decode_file(exe, os.path.join(ROOT, RT.get(ver, RT[3])))
    forms = gui.form_preview_data(rep, exe)
    print("\n==", name, rel, "forms", len(forms))
    for f in forms:
        for c in f['controls']:
            if c.get('class_name') in WANT:
                app = c.get('appearance') or {}
                if not app.get('parse_ok') or c.get('class_name') != 'TextBox':
                    print(" ", f.get('name'), c.get('class_name'),
                          c.get('name'), 'parse_ok', app.get('parse_ok'),
                          app.get('parse_error'), 'geom', c.get('geometry'),
                          'geom_conf', (c.get('geometry_evidence') or {}).get('confidence'),
                          'z', (c.get('zorder_evidence') or {}).get('basis_band'),
                          'border', (c.get('border_evidence') or {}).get('basis_band'),
                          'font', (c.get('font_evidence') or {}).get('basis_band'))
