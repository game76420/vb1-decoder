#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v34E 普查2（v32 rows_after 代理）：z 推定者的重疊對象分類、
透明 Label 水平字形帶機會、重疊區在表單 client 外機會、
color/border 殘項類別。只讀快取。"""
import pickle, collections, sys
rows = pickle.load(open(sys.argv[1], 'rb'))

def is_ph(c):
    m = c.get('missing') or ''
    return '空名槽' in m or '無控制項記錄' in m

def clean(c):
    a = c.get('appearance') or {}
    return bool(c.get('geometry') and a.get('visible') is not False
                and not c.get('outside_form_full')
                and c.get('class_name') not in
                ('Menu', 'Timer', 'VBX:CommonDialog'))

zpair = collections.Counter()
label_h = collections.Counter()
outside_inter = 0
z_inf_total = 0
color_res = collections.Counter(); border_res = collections.Counter()
for r in rows:
    for f in r['forms']:
        ctls = [c for c in f['controls'] if not is_ph(c)]
        fgeom = f.get('geometry')
        # 祖先鏈以 parent_pos（ctls 已濾 placeholder，索引可能偏移；
        # 用 name 近似：parent_name）
        for c in ctls:
            cls = c.get('class_name') or ''
            app = c.get('appearance') or {}
            conf = app.get('confidence') or {}
            if not c.get('geometry'):
                continue
            ce = c.get('color_evidence') or {}
            if ce.get('confidence') != '證實':
                color_res[cls] += 1
            be = c.get('border_evidence') or {}
            if be.get('confidence') != '證實' and \
                    conf.get('border_style') not in ('證實', '預設證實') \
                    and not app.get('fixed_chrome_proven'):
                border_res[cls] += 1
            ze = c.get('zorder_evidence') or {}
            if ze.get('confidence') == '證實' or not clean(c):
                continue
            z_inf_total += 1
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
            for o, inter in others:
                zpair[(cls, o.get('class_name'))] += 1
            # 重疊區全在表單 client 外？
            if fgeom and others and all(
                    inter[0] + inter[2] <= 0 or inter[1] + inter[3] <= 0
                    or inter[0] >= fgeom[2] or inter[1] >= fgeom[3]
                    for _o, inter in others):
                outside_inter += 1
            # 透明 Label 水平字形帶：本體或對象
            def lab_h_band(lab, inter):
                la = lab.get('appearance') or {}
                lc = la.get('confidence') or {}
                lg = lab.get('geometry_abs') or lab.get('geometry')
                cap = (lab.get('caption') or '').replace('&', '')
                fd = la.get('font') or {}
                bs = la.get('border_style')
                if bs is None:
                    bs = la.get('border_style_default')
                if not (lg and cap and '\n' not in cap
                        and la.get('back_style') == 0
                        and lc.get('back_style') == '證實'
                        and bs == 0
                        and lc.get('border_style') in ('證實', '預設證實')
                        and fd.get('size') and lc.get('font') == '證實'
                        and la.get('word_wrap') is False
                        and lc.get('word_wrap') in ('證實', '預設證實')):
                    return None
                # 保守字寬上界 1.0em/字元
                bw = int(len(cap) * fd['size'] * 20 + 0.999)
                align = la.get('alignment')
                if align in (None, 0):  # left（預設）
                    return inter[0] >= lg[0] + bw
                if align == 1:  # right
                    return inter[0] + inter[2] <= lg[0] + lg[2] - bw
                return None
            if others:
                ok = True
                any_h = False
                for o, inter in others:
                    # 祖先/後代近似跳過（parent_name）
                    if o.get('name') == c.get('parent_name') or \
                            c.get('name') == o.get('parent_name'):
                        continue
                    h1 = lab_h_band(c, inter) if cls == 'Label' else None
                    h2 = lab_h_band(o, inter) \
                        if o.get('class_name') == 'Label' else None
                    if h1 or h2:
                        any_h = True
                        continue
                    # 既有子集（垂直帶等）此處不重算，標未解
                    ok = False
                if ok and any_h:
                    label_h[cls] += 1
print('z inferred clean total', z_inf_total)
print('z pair top', zpair.most_common(25))
print('overlap inter all outside form client', outside_inter)
print('transparent label H-band full-cover candidates', label_h,
      sum(label_h.values()))
print('color_evidence not proven by cls', color_res.most_common(20))
print('border residual-ish by cls', border_res.most_common(20))
