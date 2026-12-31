#!/usr/bin/env python3
# v37 probe3: 候選子帶普查
import pickle, collections
rows = pickle.load(open('../../work_v36/d_form/rows_after.pkl', 'rb'))
C = collections.Counter
cb = C(); fore_eq_back = C(); shapevals = C(); picbox = C()
borderinf = C(); iconfit = C(); menuinf = []
for r in rows:
    for f in r['forms']:
        for c in f['controls']:
            cls = c.get('class_name'); app = c.get('appearance') or {}
            conf = app.get('confidence') or {}
            if cls == 'CommandButton' and c.get('geometry'):
                cb[(app.get('back_color') is not None,
                    conf.get('back_color'),
                    app.get('fore_color') is not None,
                    conf.get('fore_color'),
                    app.get('back_color_default'),
                    app.get('fore_color_default'))] += 1
            # fore==back opaque, font missing, caption nonempty
            if cls in ('Label', 'Frame', 'CheckBox', 'OptionButton',
                       'VBX:SSPanel') and c.get('geometry') \
                    and not app.get('font') and c.get('caption'):
                bc = app.get('back_color') or app.get('back_color_default')
                fc = app.get('fore_color') or app.get('fore_color_default')
                back = app.get('back_style')
                if back is None:
                    back = app.get('back_style_default')
                if bc and fc and bc == fc:
                    fore_eq_back[(cls, back, conf.get('back_color'),
                                  conf.get('fore_color'),
                                  conf.get('back_style'))] += 1
            if cls == 'Shape' and c.get('geometry'):
                z = (c.get('zorder_evidence') or {}).get('confidence')
                shapevals[(app.get('shape'), app.get('fill_style'),
                           app.get('back_style'), z)] += 1
            if cls == 'PictureBox' and c.get('geometry'):
                pics = [p for p in c.get('pictures') or []
                        if p.get('payload_present') and not p.get('sentinel')]
                pm = c.get('picture_mode') or {}
                g = c['geometry']
                if pics and pics[0].get('width'):
                    pw, ph = pics[0]['width'] * 15, pics[0]['height'] * 15
                    picbox[(pm.get('mode'), pw < g[2], ph < g[3],
                            (c.get('zorder_evidence') or {}).get('confidence'))] += 1
                else:
                    picbox[('nopic', pm.get('mode'))] += 1
            if cls == 'Menu':
                mev = c.get('menu_evidence') or {}
                if mev.get('confidence') not in ('證實', '預設證實'):
                    menuinf.append((r['sample'], c.get('name'),
                                    c.get('caption'), mev))
print('== CommandButton color fields')
for k, v in cb.most_common():
    print(v, k)
print('== fore==back font-missing caption nonempty')
for k, v in fore_eq_back.most_common():
    print(v, k)
print('== Shape shape/fill/back/z')
for k, v in shapevals.most_common():
    print(v, k)
print('== PictureBox pic vs geom')
for k, v in picbox.most_common():
    print(v, k)
print('== menu inferred', len(menuinf))
for m in menuinf:
    print(m)
