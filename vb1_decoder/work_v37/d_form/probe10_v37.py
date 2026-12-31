#!/usr/bin/env python3
# v37 probe10: border/color/font 推定類別分布 (近似 measure 邏輯)
import collections, pickle
rows = pickle.load(open('../../work_v36/d_form/rows_after.pkl', 'rb'))
C = collections.Counter
bord = C(); col = C(); font = C(); pic = C()
for r in rows:
    for f in r['forms']:
        for c in f['controls']:
            cls = c.get('class_name') or ''
            app = c.get('appearance') or {}
            conf = app.get('confidence') or {}
            if not c.get('geometry') or cls in ('Menu', 'Timer',
                                                'VBX:CommonDialog'):
                continue
            bev = c.get('border_evidence') or {}
            if bev.get('basis_band') == 'border_render_as_classified':
                bord[(cls, app.get('border_style'),
                      app.get('border_style_default'),
                      conf.get('border_style'),
                      app.get('parse_ok'))] += 1
            cev = c.get('color_evidence') or {}
            if cev.get('basis_band') == 'color_render_as_classified':
                col[(cls, app.get('back_color') is not None,
                     conf.get('back_color'),
                     app.get('fore_color') is not None,
                     conf.get('fore_color'))] += 1
print('== border_render_as_classified')
for k, v in bord.most_common(30):
    print(v, k)
print('== color_render_as_classified top30')
for k, v in col.most_common(30):
    print(v, k)
