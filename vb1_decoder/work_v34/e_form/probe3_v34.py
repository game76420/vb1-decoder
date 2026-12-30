#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v34E 普查3：color 殘項精確分類（複用 measure color_tiers）、
z 同色平塗重疊機會、font 殘項 caption 型態、overflow 屬性。"""
import pickle, collections, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import measure_v34 as M
rows = pickle.load(open(sys.argv[1], 'rb'))

def is_ph(c):
    m = c.get('missing') or ''
    return '空名槽' in m or '無控制項記錄' in m

color_res = collections.Counter(); font_res = collections.Counter()
cap_pat = collections.Counter()
for r in rows:
    for f in r['forms']:
        fapp = f.get('appearance') or {}
        if f.get('geometry') and fapp.get('back_color') is None:
            color_res[('Form', 'default' if fapp.get(
                'back_color_default') is not None else 'none',
                (fapp.get('confidence') or {}).get('back_color'))] += 1
        elif f.get('geometry') and (fapp.get('confidence') or {}).get(
                'back_color') != '證實':
            color_res[('Form', 'stored_inferred')] += 1
        for c in f['controls']:
            if is_ph(c):
                continue
            cls = c.get('class_name') or ''
            if cls in M.NONVISUAL or cls == 'Menu':
                continue
            app = c.get('appearance') or {}
            if c.get('geometry'):
                _pt, _pb, rt, rb = M.color_tiers(app, cls)
                ce = c.get('color_evidence') or {}
                if rt != 'proven' and not (
                        ce.get('basis_band') in
                        (M.NEW_BANDS_V29 | M.NEW_BANDS_V31)):
                    color_res[(cls, rb)] += 1
            if cls in M.TEXT_BEARING and c.get('geometry'):
                fd = app.get('font')
                fe = c.get('font_evidence') or {}
                if not fd and fe.get('confidence') != '證實':
                    font_res[cls] += 1
                    cap = c.get('caption') or ''
                    txt = c.get('text') if isinstance(
                        c.get('text'), str) else ''
                    s = cap or txt or ''
                    if s and not any(ch.isalnum() for ch in s):
                        cap_pat[(cls, repr(s[:20]))] += 1
print('COLOR residual exact', color_res.most_common(30),
      sum(color_res.values()))
print('FONT residual by cls', font_res.most_common(30),
      sum(font_res.values()))
print('FONT residual non-alnum caption', cap_pat.most_common(20))

# z 同色平塗：Label/SSPanel/PictureBox 空字、無邊框/斜邊內部
def flat_color(c):
    cls = c.get('class_name')
    app = c.get('appearance') or {}
    conf = app.get('confidence') or {}
    col = app.get('back_color') or app.get('back_color_default')
    if not col or conf.get('back_color') not in ('證實', '預設證實'):
        return None
    if cls == 'Label':
        bs = app.get('border_style')
        if bs is None:
            bs = app.get('border_style_default')
        if (c.get('caption') == '' and bs == 0
                and app.get('back_style') != 0):
            return col
    if cls == 'PictureBox':
        bs = app.get('border_style')
        if bs is None:
            bs = app.get('border_style_default')
        pics = [p for p in c.get('pictures') or []
                if p.get('payload_present') and not p.get('sentinel')]
        if not pics and bs == 0:
            return col
    if cls == 'VBX:SSPanel':
        if c.get('caption') == '':
            return col
    return None

def clean(c):
    a = c.get('appearance') or {}
    return bool(c.get('geometry') and a.get('visible') is not False
                and not c.get('outside_form_full')
                and c.get('class_name') not in
                ('Menu', 'Timer', 'VBX:CommonDialog'))

flat_cand = collections.Counter(); flat_pairs = collections.Counter()
for r in rows:
    for f in r['forms']:
        ctls = [c for c in f['controls'] if not is_ph(c)]
        for c in ctls:
            ze = c.get('zorder_evidence') or {}
            if ze.get('confidence') == '證實' or not clean(c):
                continue
            g = c.get('geometry_abs') or c['geometry']
            others = []
            for o in ctls:
                if o is c or not clean(o):
                    continue
                og = o.get('geometry_abs') or o['geometry']
                ix0, iy0 = max(g[0], og[0]), max(g[1], og[1])
                ix1 = min(g[0] + g[2], og[0] + og[2])
                iy1 = min(g[1] + g[3], og[1] + og[3])
                if ix1 > ix0 and iy1 > iy0:
                    others.append((o, (ix0, iy0, ix1 - ix0, iy1 - iy0)))
            if not others:
                continue
            # 全部對象皆同色平塗（且本體亦同色平塗或對象平塗色=
            # 本體平塗色）才計；祖先關係此處以 parent_name 近似，
            # 正式實作以 parent_pos 祖先鏈為準，普查為上界
            fc = flat_color(c)
            if fc and all(flat_color(o) == fc for o, _i in others):
                flat_cand[c.get('class_name')] += 1
            for o, _i in others:
                if fc and flat_color(o) == fc:
                    flat_pairs[(c.get('class_name'),
                                o.get('class_name'))] += 1
print('Z flat-same-color full-cover candidates', flat_cand,
      sum(flat_cand.values()))
print('Z flat pairs', flat_pairs.most_common(10))
