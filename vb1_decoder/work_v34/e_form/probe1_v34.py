#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v34E 普查1（v32 rows_after 代理）：form icon / color / border /
font / z 殘項分類。只讀快取，不執行樣本。"""
import pickle, collections, sys
rows = pickle.load(open(sys.argv[1], 'rb'))

def is_ph(c):
    m = c.get('missing') or ''
    return '空名槽' in m or '無控制項記錄' in m

# form icon: measure 口徑 payload+decode_ok+非 sentinel
icon = collections.Counter(); icon_ex = []
for r in rows:
    for f in r['forms']:
        for p in f.get('pictures') or []:
            if p.get('prop') != 0x23 or p.get('sentinel'):
                continue
            if not (p.get('payload_present') and p.get('decode_ok')):
                icon[('not_drawn', p.get('payload_present'),
                      p.get('decode_ok'))] += 1
                continue
            app = f.get('appearance') or {}
            props = app.get('props') or {}
            bs = app.get('border_style')
            if bs is None:
                bs = app.get('border_style_default')
            icon[('drawn', 'bs', bs, 'p38', props.get('38'),
                  'p39', props.get('39'), 'p40', props.get('40'),
                  'parse_ok', app.get('parse_ok'),
                  'size', p.get('width'), p.get('height'))] += 1
            if props.get('40') == 0 or bs == 0:
                icon_ex.append((r['sample'], f.get('name'), bs,
                                props.get('38'), props.get('39'),
                                props.get('40')))
print('ICON drawn total', sum(v for k, v in icon.items()
                               if k[0] == 'drawn'))
for k, v in icon.most_common(30):
    print(' icon', k, v)
print(' icon bs0-or-p40=0 examples', icon_ex[:20], len(icon_ex))

# color/border/font/z 殘項 by class（近似 measure 分類）
color_inf = collections.Counter(); border_inf = collections.Counter()
font_inf = collections.Counter(); z_other = collections.Counter()
shape_vals = collections.Counter(); label_trans = collections.Counter()
for r in rows:
    for f in r['forms']:
        ctls = [c for c in f['controls'] if not is_ph(c)]
        for c in ctls:
            cls = c.get('class_name') or ''
            app = c.get('appearance') or {}
            conf = app.get('confidence') or {}
            if not c.get('geometry') or cls in ('Menu', 'Timer',
                                                'VBX:CommonDialog'):
                continue
            ce = c.get('color_evidence') or {}
            if ce.get('confidence') != '證實':
                # 已存證實色者 measure 計證實，排除
                used = [k for k in ('back_color', 'fore_color',
                                    'border_color', 'fill_color')
                        if app.get(k) is not None
                        and conf.get(k) == '證實']
                if not used:
                    color_inf[(cls, app.get('back_color') is not None,
                               app.get('back_color_default')
                               is not None,
                               app.get('fore_color') is not None,
                               app.get('fore_color_default')
                               is not None)] += 1
            be = c.get('border_evidence') or {}
            if be.get('confidence') != '證實' and \
                    conf.get('border_style') not in ('證實', '預設證實') \
                    and not app.get('fixed_chrome_proven'):
                border_inf[(cls, app.get('parse_ok'))] += 1
            fe = c.get('font_evidence') or {}
            if not app.get('font') and fe.get('confidence') != '證實':
                cap = c.get('caption') or ''
                txt = c.get('text') if isinstance(c.get('text'), str) else ''
                font_inf[(cls, 'cap' if cap.strip() else
                          'txt' if (txt or '').strip() else 'none',
                          app.get('parse_ok'))] += 1
            if cls == 'Shape':
                shape_vals[(app.get('shape'), app.get('back_style'),
                            app.get('fill_style'),
                            app.get('border_style'))] += 1
            if cls == 'Label' and app.get('back_style') == 0:
                fd = app.get('font') or {}
                label_trans[(bool(fd), fd.get('size'),
                             app.get('word_wrap'),
                             app.get('alignment'))] += 1
print('COLOR inferred-ish', color_inf.most_common(25))
print('BORDER inferred-ish', border_inf.most_common(25))
print('FONT inferred-ish', font_inf.most_common(25))
print('SHAPE vals', shape_vals.most_common(20))
print('LABEL transparent font/ww/align', label_trans.most_common(20))
