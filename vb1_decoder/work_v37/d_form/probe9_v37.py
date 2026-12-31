#!/usr/bin/env python3
# v37 probe9: z 新子帶 + 字型同色候選模擬 (v36 rows)
import collections, os, pickle, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "pkg_before"))
import vb1_gui as gui
rows = pickle.load(open('../../work_v36/d_form/rows_after.pkl', 'rb'))
for r in rows:
    for f in r['forms']:
        for c in f['controls']:
            for p in c.get('pictures') or []:
                if p.get('payload_present'):
                    p['payload'] = b'x'

def flat37(ctl, inter, cb_face=False):
    old = gui._fp_flat_paint_color_at(ctl, inter, True)
    if old:
        return old
    cls = ctl.get('class_name') or ''
    app = ctl.get('appearance') or {}
    conf = app.get('confidence') or {}
    if not app.get('parse_ok'):
        return None
    g = ctl.get('geometry_abs') or ctl.get('geometry')
    if not g:
        return None
    def inset(m):
        return (inter[0] >= g[0] + m and inter[1] >= g[1] + m
                and inter[0] + inter[2] <= g[0] + g[2] - m
                and inter[1] + inter[3] <= g[1] + g[3] - m)
    col = app.get('back_color') or app.get('back_color_default')
    col_ok = bool(col and conf.get('back_color') in ('證實', '預設證實'))
    bs = app.get('border_style')
    if bs is None:
        bs = app.get('border_style_default')
    bs_ok = conf.get('border_style') in ('證實', '預設證實')
    cap = ctl.get('caption') or ''
    font = app.get('font') or {}
    band = int(font['size'] * 20 * 1.5 + 0.999) \
        if font.get('size') and conf.get('font') == '證實' else None
    tw = int(len(cap.replace('&', '', 1)) * font['size'] * 20 * 1.2 + 0.999) \
        if band and cap else None
    # 1 PictureBox 有圖 crop, 圖外平塗
    if cls == 'PictureBox' and col_ok and bs in (0, 1) and bs_ok:
        pics = [p for p in ctl.get('pictures') or []
                if p.get('payload') and not p.get('sentinel')]
        pm = ctl.get('picture_mode') or {}
        if pics and pics[0].get('width') and pm.get('mode') == 'crop-top-left':
            pw, ph = pics[0]['width'] * 15, pics[0]['height'] * 15
            if (inter[0] >= g[0] + pw or inter[1] >= g[1] + ph) \
                    and inset(30 if bs == 1 else 0):
                return col
        return None
    # 2 Label 不透明有字, 字形矩形外平塗
    if cls == 'Label' and cap and '\n' not in cap and col_ok and band \
            and app.get('word_wrap') is False \
            and conf.get('word_wrap') in ('證實', '預設證實'):
        back = app.get('back_style')
        if back is None:
            back = app.get('back_style_default')
        align = app.get('alignment')
        if align is None:
            align = app.get('alignment_default')
        if back == 1 and conf.get('back_style') in ('證實', '預設證實') \
                and bs in (0, 1) and bs_ok \
                and conf.get('alignment') in ('證實', '預設證實') \
                and inset(30 if bs == 1 else 0):
            if inter[1] >= g[1] + band:
                return col
            if align == 0 and inter[0] >= g[0] + tw:
                return col
            if align == 1 and inter[0] + inter[2] <= g[0] + g[2] - tw:
                return col
            if align == 2:
                cx = g[0] + g[2] / 2
                if inter[0] + inter[2] <= cx - tw / 2 \
                        or inter[0] >= cx + tw / 2:
                    return col
        return None
    # 3 Frame 字形右側平塗
    if cls == 'Frame' and cap and col_ok and band and inset(120):
        if inter[0] >= g[0] + tw + 240 or inter[1] >= g[1] + band:
            return col
        return None
    # 4 SSPanel 九宮格字形矩形外平塗 (flood 0)
    if cls == 'VBX:SSPanel' and cap and '\n' not in cap and col_ok \
            and band and inset(90):
        flood = app.get('flood_type')
        if flood is None:
            flood = app.get('flood_type_default')
        align = app.get('alignment')
        if align is None:
            align = app.get('alignment_default')
        if flood == 0 and align is not None \
                and conf.get('alignment') in ('證實', '預設證實'):
            horiz, vert = align % 3, align // 3  # 0左1中2右? 待查
            # 依註解: 0左上1左中2左下3右上4右中5右下6中上7中中8中下
            horiz = (0, 0, 0, 2, 2, 2, 1, 1, 1)[align]
            vert = (0, 1, 2, 0, 1, 2, 0, 1, 2)[align]
            gx0 = g[0] if horiz == 0 else g[0] + g[2] - tw if horiz == 2 \
                else g[0] + g[2] / 2 - tw / 2
            gx1 = gx0 + tw
            gy0 = g[1] if vert == 0 else g[1] + g[3] - band if vert == 2 \
                else g[1] + g[3] / 2 - band / 2
            gy1 = gy0 + band
            if inter[0] >= gx1 or inter[0] + inter[2] <= gx0 \
                    or inter[1] >= gy1 or inter[1] + inter[3] <= gy0:
                return col
        return None
    # 5 SSCommand 面色平塗 (MODEL 無 BackColor, parent Button)
    if cls == 'VBX:SSCommand' and inset(60) and not any(
            p.get('payload') for p in ctl.get('pictures') or []):
        if not cap:
            return '#c0c0c0'
        if '\n' not in cap and band:
            cx, cy = g[0] + g[2] / 2, g[1] + g[3] / 2
            if inter[0] >= cx + tw / 2 or inter[0] + inter[2] <= cx - tw / 2 \
                    or inter[1] >= cy + band / 2 \
                    or inter[1] + inter[3] <= cy - band / 2:
                return '#c0c0c0'
        return None
    # 6 CommandButton 底色缺存面色 (模擬開關)
    if cb_face and cls == 'CommandButton' and inset(60) \
            and not app.get('back_color') and not any(
                p.get('payload') for p in ctl.get('pictures') or []):
        if not cap:
            return '#c0c0c0'
        if '\n' not in cap and band:
            cx, cy = g[0] + g[2] / 2, g[1] + g[3] / 2
            if inter[0] >= cx + tw / 2 or inter[0] + inter[2] <= cx - tw / 2 \
                    or inter[1] >= cy + band / 2 \
                    or inter[1] + inter[3] <= cy - band / 2:
                return '#c0c0c0'
        return None
    # 7 CheckBox/OptionButton 字形+方框外平塗
    if cls in ('CheckBox', 'OptionButton') and cap and '\n' not in cap \
            and col_ok and band:
        align = app.get('alignment')
        if align is None:
            align = app.get('alignment_default')
        if conf.get('alignment') in ('證實', '預設證實'):
            cy = g[1] + g[3] / 2
            if align == 0:
                if inter[0] >= g[0] + 270 + tw \
                        or inter[1] >= cy + band / 2 \
                        or inter[1] + inter[3] <= cy - band / 2:
                    # 上下界外仍可能含方框 (方框高195置中)
                    if inter[0] >= g[0] + 270 + tw or (
                            inter[1] >= cy + max(band, 210) / 2
                            or inter[1] + inter[3] <= cy - max(band, 210) / 2):
                        return col
            elif align == 1:
                if inter[0] + inter[2] <= g[0] + g[2] - 270 - tw or (
                        inter[1] >= cy + max(band, 210) / 2
                        or inter[1] + inter[3] <= cy - max(band, 210) / 2):
                    return col
        return None
    # 8 TextBox 單行文字右側/下方平塗
    txt = ctl.get('text') or ''
    if cls == 'TextBox' and txt and col_ok and band \
            and app.get('multi_line') is False \
            and conf.get('multi_line') in ('證實', '預設證實') \
            and bs in (0, 1) and bs_ok and inset(45 if bs == 1 else 0):
        ttw = int(len(txt) * font['size'] * 20 * 1.2 + 0.999)
        align = app.get('alignment')
        if align is None:
            align = app.get('alignment_default')
        if inter[1] >= g[1] + band:
            return col
        if align == 0 and inter[0] >= g[0] + ttw + 120:
            return col
        if align == 1 and inter[0] + inter[2] <= g[0] + g[2] - ttw - 120:
            return col
        if align == 2:
            cx = g[0] + g[2] / 2
            if inter[0] + inter[2] <= cx - ttw / 2 \
                    or inter[0] >= cx + ttw / 2:
                return col
        return None
    return None

def subset37(ctl, other, inter):
    # SSCheck/SSOption/SSFrame 透明底繪製子集不交
    for x in (ctl, other):
        cls = x.get('class_name')
        app = x.get('appearance') or {}
        conf = app.get('confidence') or {}
        g = x.get('geometry_abs') or x.get('geometry')
        if not g or not app.get('parse_ok'):
            continue
        cap = x.get('caption') or ''
        font = app.get('font') or {}
        band = int(font['size'] * 20 * 1.5 + 0.999) \
            if font.get('size') and conf.get('font') == '證實' else None
        if cls in ('VBX:SSCheck', 'VBX:SSOption') and band and cap \
                and '\n' not in cap:
            tw = int(len(cap.replace('&', '', 1)) * font['size'] * 20 * 1.2 + 0.999)
            align = app.get('alignment')
            if align is None:
                align = app.get('alignment_default')
            cy = g[1] + g[3] / 2
            hh = max(band, 210) / 2
            if inter[1] >= cy + hh or inter[1] + inter[3] <= cy - hh:
                return True
            if align == 0 and inter[0] >= g[0] + 270 + tw:
                return True
            if align == 1 and inter[0] + inter[2] <= g[0] + g[2] - 270 - tw:
                return True
        if cls == 'VBX:SSFrame':
            # 框線在邊緣+caption 頂帶; 內部嚴格內縮且在 caption 帶下
            if inter[0] > g[0] + 150 and inter[1] > g[1] + 300 \
                    and inter[0] + inter[2] < g[0] + g[2] - 150 \
                    and inter[1] + inter[3] < g[1] + g[3] - 150:
                return True
    return False

def clean(c):
    a = c.get('appearance') or {}
    return bool(c.get('geometry') and a.get('visible') is not False
                and not c.get('outside_form_full')
                and c.get('class_name') not in
                ('Menu', 'Timer', 'VBX:CommonDialog'))

for cb_face in (False, True):
    gain = collections.Counter()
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
                        blockers.append((j, o, (ix0, iy0, ix1 - ix0, iy1 - iy0)))
                if not blockers:
                    continue
                def ok(j, o, inter):
                    return (j in anc[i] or i in anc[j]
                            or gui._fp_draws_nothing_proven(o)
                            or gui._fp_painted_subset_disjoint(
                                c, o, inter, f.get('geometry'), ctls)
                            or subset37(c, o, inter)
                            or (flat37(c, inter, cb_face)
                                and flat37(c, inter, cb_face)
                                == flat37(o, inter, cb_face)))
                if all(ok(j, o, inter) for j, o, inter in blockers):
                    gain[c.get('class_name')] += 1
    print('cb_face', cb_face, 'z gain total', sum(gain.values()))
    for k, v in gain.most_common():
        print(' ', v, k)

# 字型同色不可見
fc = collections.Counter()
for r in rows:
    for f in r['forms']:
        for c in f['controls']:
            cls = c.get('class_name')
            app = c.get('appearance') or {}
            conf = app.get('confidence') or {}
            if not c.get('geometry') or app.get('font'):
                continue
            cap = c.get('caption') or c.get('text') or ''
            if not cap.strip():
                continue
            bc = app.get('back_color') or app.get('back_color_default')
            fc_ = app.get('fore_color') or app.get('fore_color_default')
            if bc and fc_ and bc == fc_ \
                    and conf.get('back_color') in ('證實', '預設證實') \
                    and conf.get('fore_color') in ('證實', '預設證實'):
                back = app.get('back_style')
                if back is None:
                    back = app.get('back_style_default')
                fc[(cls, back, conf.get('back_style'))] += 1
print('font fore==back candidates')
for k, v in fc.most_common():
    print(v, k)
