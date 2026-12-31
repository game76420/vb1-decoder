#!/usr/bin/env python3
# v37 probe2: 長尾分布盤點 (v36 rows_after, 92支)
import pickle, collections
rows = pickle.load(open('../../work_v36/d_form/rows_after.pkl', 'rb'))
C = collections.Counter
fontcls, colband, bordband, parsefail, zband = C(), C(), C(), C(), C()
fontinf = C(); colinf = C(); bordinf = C()
for r in rows:
    for f in r['forms']:
        for c in f['controls']:
            cls = c.get('class_name'); app = c.get('appearance') or {}
            if c.get('geometry'):
                fontcls[(cls, (c.get('font_evidence') or {}).get('basis_band'))] += 1
                zband[(cls, (c.get('zorder_evidence') or {}).get('confidence'))] += 1
            if app and not app.get('parse_ok'):
                parsefail[(cls, app.get('parse_error'))] += 1
print('== font_evidence band x class (geom only) top')
for k, v in fontcls.most_common(40):
    print(v, k)
print('== z inferred by class')
for (cls, conf), v in sorted(zband.items(), key=lambda x: -x[1]):
    if conf == '推定':
        print(v, cls)
print('== parse_ok False')
for k, v in parsefail.most_common(40):
    print(v, k)
# CSFORM/CSPict/MsgBlaster/CGroupBox detail
print('== geom unresolved detail')
for r in rows:
    for f in r['forms']:
        for c in f['controls']:
            if c.get('class_name') in ('VBX:CSFORM', 'VBX:CSPict',
                                       'VBX:MsgBlaster', 'VBX:CGroupBox') \
                    and not c.get('geometry'):
                app = c.get('appearance') or {}
                print(r['sample'], f.get('name'), c.get('class_name'),
                      c.get('name'), 'formgeom', f.get('geometry'),
                      'parse_ok', app.get('parse_ok'),
                      'props', app.get('props'))
