#!/usr/bin/env python3
# v37 probe18: z band 變化明細
import pickle
B = pickle.load(open('rows_before.pkl', 'rb'))
A = pickle.load(open('rows_after.pkl', 'rb'))
def ctls(rows):
    for r in rows:
        for f in r['forms']:
            for c in f['controls']:
                yield r['sample'], f.get('name'), c
for (sn, fn, b), (_, _, a) in zip(ctls(B), ctls(A)):
    bb = (b.get('zorder_evidence') or {}).get('basis_band')
    ab = (a.get('zorder_evidence') or {}).get('basis_band')
    if bb != ab:
        print(sn, fn, a.get('class_name'), a.get('name'), bb, '->', ab,
              'props', sorted(((a.get('appearance') or {}).get('props')
                               or {}).keys()))
