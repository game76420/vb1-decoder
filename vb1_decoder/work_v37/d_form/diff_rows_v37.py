#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v36D rows before/after 差異: 證據分級變化明細 (靜態)。"""
import pickle, collections
B = pickle.load(open('rows_before.pkl', 'rb'))
A = pickle.load(open('rows_after.pkl', 'rb'))
def controls(rows):
    for s in rows:
        for f in s.get('forms') or []:
            for c in f.get('controls') or []:
                yield s.get('name'), f.get('name'), c
bc = list(controls(B)); ac = list(controls(A))
print('controls', len(bc), len(ac))
chg = collections.Counter()
for (sn, fn, b), (_, _, a) in zip(bc, ac):
    for key in ('geometry_evidence', 'color_evidence',
                'font_evidence', 'border_evidence',
                'zorder_evidence', 'menu_evidence'):
        bv = (b.get(key) or {}).get('confidence')
        av = (a.get(key) or {}).get('confidence')
        bb = (b.get(key) or {}).get('basis_band')
        ab = (a.get(key) or {}).get('basis_band')
        if bv != av or bb != ab:
            chg[(key, bv, av, bb, ab)] += 1
            if bv in ('證實', '預設證實') and av not in ('證實', '預設證實'):
                print('LOSS', sn, fn, a.get('class_name'),
                      a.get('name'), key, bv, bb, '->', av, ab)
    ba = b.get('appearance') or {}; aa = a.get('appearance') or {}
    if ba.get('parse_ok') != aa.get('parse_ok'):
        chg[('parse_ok', ba.get('parse_ok'), aa.get('parse_ok'))] += 1
        print('PARSE', sn, fn, a.get('class_name'), a.get('name'),
              ba.get('parse_ok'), '->', aa.get('parse_ok'),
              aa.get('parse_error'))
    for fld in ('back_color', 'fore_color', 'border_style', 'font'):
        bconf = (ba.get('confidence') or {}).get(fld)
        aconf = (aa.get('confidence') or {}).get(fld)
        if bconf != aconf:
            chg[('conf', fld, bconf, aconf)] += 1
            if bconf in ('證實', '預設證實') and aconf not in (
                    '證實', '預設證實'):
                print('CONFLOSS', sn, fn, a.get('class_name'),
                      a.get('name'), fld, bconf, '->', aconf,
                      'bval', ba.get(fld), 'aval', aa.get(fld))
for k, v in sorted(chg.items(), key=lambda x: -x[1]):
    print(v, k)
