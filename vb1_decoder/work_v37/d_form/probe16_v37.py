#!/usr/bin/env python3
# v37 probe16: font same-color 未計原因 + VBMsg tail
import pickle, collections
rows = pickle.load(open('rows_after.pkl', 'rb'))
c = collections.Counter()
for r in rows:
    for f in r['forms']:
        for ctl in f['controls']:
            if ctl.get('class_name') != 'Label' or not ctl.get('geometry'):
                continue
            app = ctl.get('appearance') or {}
            conf = app.get('confidence') or {}
            bc = app.get('back_color') or app.get('back_color_default')
            fc = app.get('fore_color') or app.get('fore_color_default')
            back = app.get('back_style')
            if back is None:
                back = app.get('back_style_default')
            if bc and fc and bc == fc and back == 1 \
                    and (ctl.get('caption') or '').strip():
                c[(bool(app.get('font')), conf.get('back_style'),
                   conf.get('back_color'), conf.get('fore_color'),
                   (ctl.get('font_evidence') or {}).get('basis_band'))] += 1
                print(r['sample'], f.get('name'), ctl.get('name'),
                      repr(ctl.get('caption')), 'font', app.get('font'),
                      conf.get('back_style'), conf.get('back_color'),
                      conf.get('fore_color'),
                      (ctl.get('font_evidence') or {}).get('basis_band'))
print(c)
