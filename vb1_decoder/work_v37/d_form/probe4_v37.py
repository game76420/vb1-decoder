#!/usr/bin/env python3
# v37 probe4: 預設欄分級 + z 推定重疊對組合模擬
import pickle, collections
rows = pickle.load(open('../../work_v36/d_form/rows_after.pkl', 'rb'))
C = collections.Counter
for cls_want in ('Shape', 'Label', 'VBX:SSPanel', 'VBX:SSCommand',
                 'CheckBox', 'Frame', 'PictureBox', 'Image'):
    cc = C()
    for r in rows:
        for f in r['forms']:
            for c in f['controls']:
                if c.get('class_name') != cls_want or not c.get('geometry'):
                    continue
                app = c.get('appearance') or {}
                conf = app.get('confidence') or {}
                cc[(app.get('back_style'), app.get('back_style_default'),
                    conf.get('back_style'), app.get('fill_style'),
                    conf.get('fill_style'), app.get('border_style'),
                    app.get('border_style_default'),
                    conf.get('border_style'))] += 1
    print('==', cls_want, 'back/backdef/backconf/fill/fillconf/bs/bsdef/bsconf')
    for k, v in cc.most_common(12):
        print(v, k)

# z inferred blocking pairs
def clean(c):
    a = c.get('appearance') or {}
    return bool(c.get('geometry') and a.get('visible') is not False
                and not c.get('outside_form_full')
                and c.get('class_name') not in
                ('Menu', 'Timer', 'VBX:CommonDialog'))
pairs = C(); rel = C()
for r in rows:
    for f in r['forms']:
        ctls = f['controls']
        anc = []
        for c in ctls:
            s = set(); p = c.get('parent_pos'); n = 0
            while p is not None and 0 <= p < len(ctls) and n < 64:
                s.add(p); p = ctls[p].get('parent_pos'); n += 1
            anc.append(s)
        for i, c in enumerate(ctls):
            if (c.get('zorder_evidence') or {}).get('confidence') != '推定':
                continue
            if not clean(c):
                continue
            g = c.get('geometry_abs') or c['geometry']
            blockers = []
            for j, o in enumerate(ctls):
                if j == i or not clean(o):
                    continue
                og = o.get('geometry_abs') or o['geometry']
                ix0, iy0 = max(g[0], og[0]), max(g[1], og[1])
                ix1 = min(g[0] + g[2], og[0] + og[2])
                iy1 = min(g[1] + g[3], og[1] + og[3])
                if ix1 > ix0 and iy1 > iy0:
                    if j in anc[i] or i in anc[j]:
                        continue
                    blockers.append((o, (ix0, iy0, ix1 - ix0, iy1 - iy0)))
            for o, inter in blockers:
                pairs[(c.get('class_name'), o.get('class_name'))] += 1
            if len(blockers) == 1:
                o, inter = blockers[0]
                og = o.get('geometry_abs') or o['geometry']
                key = []
                if inter[2] * inter[3] <= 0.05 * g[2] * g[3]:
                    key.append('inter<=5%self')
                if inter[0] >= g[0] + g[2] - 60:
                    key.append('right-edge60')
                if inter[1] >= g[1] + g[3] - 60:
                    key.append('bottom-edge60')
                if inter[0] + inter[2] <= g[0] + 60:
                    key.append('left-edge60')
                if inter[1] + inter[3] <= g[1] + 60:
                    key.append('top-edge60')
                rel[(c.get('class_name'), o.get('class_name'),
                     ','.join(key) or 'mid')] += 1
print('== z inferred blocking pairs (non-ancestor) top40')
for k, v in pairs.most_common(40):
    print(v, k)
print('== single-blocker relation top40')
for k, v in rel.most_common(40):
    print(v, k)
