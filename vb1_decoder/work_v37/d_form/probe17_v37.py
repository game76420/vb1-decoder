#!/usr/bin/env python3
# v37 probe17: 文法類別修前/修後 color/border/font 分級
import pickle
B = pickle.load(open('rows_before.pkl', 'rb'))
A = pickle.load(open('rows_after.pkl', 'rb'))
WANT = {'VBX:MhInput', 'VBX:Mh3dCalendar', 'VBX:VideoSoftIndexTab',
        'VBX:vsPrinter', 'VBX:vsInForm', 'VBX:VBMsg', 'TextBox'}
def ctls(rows):
    for r in rows:
        for f in r['forms']:
            for c in f['controls']:
                yield r['sample'], f.get('name'), c
for (sn, fn, b), (_, _, a) in zip(ctls(B), ctls(A)):
    if a.get('class_name') not in WANT:
        continue
    if a.get('class_name') == 'TextBox' and '42' not in (
            (a.get('appearance') or {}).get('props') or {}):
        continue
    ba, aa = b.get('appearance') or {}, a.get('appearance') or {}
    print(sn, fn, a.get('class_name'), a.get('name'),
          'parse', ba.get('parse_ok'), '->', aa.get('parse_ok'),
          'propsB', sorted((ba.get('props') or {}).keys()),
          'backconf', (ba.get('confidence') or {}).get('back_color'),
          '->', (aa.get('confidence') or {}).get('back_color'),
          'foreconf', (ba.get('confidence') or {}).get('fore_color'),
          '->', (aa.get('confidence') or {}).get('fore_color'),
          'bsconf', (ba.get('confidence') or {}).get('border_style'),
          '->', (aa.get('confidence') or {}).get('border_style'),
          'fontconf', (ba.get('confidence') or {}).get('font'),
          '->', (aa.get('confidence') or {}).get('font'),
          'fontband', (b.get('font_evidence') or {}).get('basis_band'),
          '->', (a.get('font_evidence') or {}).get('basis_band'))
