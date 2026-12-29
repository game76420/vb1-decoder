#!/usr/bin/env python3
"""VBX MODEL 解析探針（靜態）：VBGetModelInfo 機器碼型式 -> MODELINFO/MODEL -> pprops/pevents。"""
import struct, sys, os, glob, collections, re

def ne_parse(data):
    ne = struct.unpack_from("<H", data, 0x3c)[0]
    align = data[ne + 0x32]
    cseg, cmod = struct.unpack_from("<HH", data, ne + 0x1c)
    seg_off, res_off = struct.unpack_from("<HH", data, ne + 0x22)
    resname_off, modref_off, impname_off = struct.unpack_from("<HHH", data, ne + 0x26)
    autodata = struct.unpack_from("<H", data, ne + 0x0e)[0]
    segs = []
    for i in range(cseg):
        sector, length, sflags, minalloc = struct.unpack_from("<HHHH", data, ne + seg_off + i * 8)
        segs.append(dict(index=i + 1, file_off=sector << align, length=length, flags=sflags,
                         data=data[sector << align:(sector << align) + length]))
    return ne, segs, autodata, resname_off

def ne_exports(data):
    ne, segs, autodata, resname_off = ne_parse(data)
    entry_off, entry_len = struct.unpack_from("<HH", data, ne + 4)
    nonres = struct.unpack_from("<I", data, ne + 0x2c)[0]
    names = {}
    for base in (ne + resname_off, nonres):
        p = base
        while p < len(data) and data[p]:
            ln = data[p]
            names[struct.unpack_from("<H", data, p + 1 + ln)[0]] = data[p + 1:p + 1 + ln].decode('latin1')
            p += 1 + ln + 2
    ents = {}; p = ne + entry_off; ordinal = 1
    while p < ne + entry_off + entry_len:
        cnt, typ = data[p], data[p + 1]; p += 2
        if not cnt: break
        if typ == 0:
            ordinal += cnt; continue
        for _ in range(cnt):
            if typ == 0xff:
                fl = data[p]; seg = data[p + 3]; off = struct.unpack_from("<H", data, p + 4)[0]; p += 6
            else:
                fl = data[p]; seg = typ; off = struct.unpack_from("<H", data, p + 1)[0]; p += 3
            ents[ordinal] = (seg, off, fl); ordinal += 1
    return [(o, names.get(o),) + ents[o] for o in sorted(ents)], names.get(0), segs, autodata

def _follow_mov(code, pos):
    """自 pos 模擬跳躍直到 mov ax,imm16，回 imm 或 None。"""
    for _ in range(16):
        if pos >= len(code): return None
        op = code[pos]
        if op == 0xb8 and pos + 2 < len(code):
            return struct.unpack_from("<H", code, pos + 1)[0]
        if op == 0xeb:
            pos += 2 + struct.unpack_from("<b", code, pos + 1)[0]; continue
        if op == 0xe9:
            pos += 3 + struct.unpack_from("<h", code, pos + 1)[0]; continue
        if op == 0x90:
            pos += 1; continue
        return None
    return None

def modelinfo_offsets(code):
    """VBGetModelInfo：回 [(min_version, offset), ...] 依版本門檻。
    型式：cmp [bp+6]/bx,imm16; jae/jb; mov ax,imm ... 或單一 mov ax,imm; mov dx,ds。"""
    out = []
    # cmp patterns: 81 7e 06 imm16 / 81 fb imm16 (cmp bx,imm)
    cmps = []
    for pat in (b'\x81\x7e\x06', b'\x81\xfb'):
        start = 0
        while True:
            i = code.find(pat, start)
            if i < 0 or i > 40: break
            imm_off = i + len(pat)
            imm = struct.unpack_from("<H", code, imm_off)[0]
            j = imm_off + 2
            if j < len(code) and code[j] in (0x72, 0x73):
                rel = struct.unpack_from("<b", code, j + 1)[0]
                taken = _follow_mov(code, j + 2 + rel)
                fall = _follow_mov(code, j + 2)
                if code[j] == 0x73:  # jae: taken = >= imm
                    cmps.append((imm, taken, fall))
                else:  # jb: taken = < imm
                    cmps.append((imm, fall, taken))
            start = i + 1
    if cmps:
        # build version ranges: thresholds sorted; each cmp gives ge/lt offsets,
        # but chained cmps (VB3) need path simulation per version value
        for ver in (0x100, 0x200, 0x300):
            # simulate from first cmp
            pos = None
            # find first cmp position
            first = min(code.find(p) for p in (b'\x81\x7e\x06', b'\x81\xfb') if code.find(p) >= 0)
            # walk: at cmp, decide branch; mov -> done; cmp again -> decide
            p = first
            for _ in range(32):
                if code[p:p+3] == b'\x81\x7e\x06':
                    imm = struct.unpack_from("<H", code, p + 3)[0]; j = p + 5
                elif code[p:p+2] == b'\x81\xfb':
                    imm = struct.unpack_from("<H", code, p + 2)[0]; j = p + 4
                elif code[p] == 0xb8:
                    pos = struct.unpack_from("<H", code, p + 1)[0]; break
                elif code[p] == 0xeb:
                    p += 2 + struct.unpack_from("<b", code, p + 1)[0]; continue
                elif code[p] == 0xe9:
                    p += 3 + struct.unpack_from("<h", code, p + 1)[0]; continue
                elif code[p] == 0x90:
                    p += 1; continue
                else:
                    break
                if code[j] in (0x72, 0x73):
                    rel = struct.unpack_from("<b", code, j + 1)[0]
                    taken = (ver >= imm) if code[j] == 0x73 else (ver < imm)
                    p = j + 2 + rel if taken else j + 2
                    continue
                break
            if pos is not None:
                out.append((ver, pos))
        return out
    # single mov ax,imm; mov dx,ds (8c da)
    m = re.search(rb'\xb8(..)\x8c\xda', code[:64], re.S)
    if m:
        return [(0, struct.unpack_from("<H", m.group(1))[0])]
    return []

def cstr(d, off):
    if not off or off >= len(d): return None
    e = d.find(b'\0', off)
    if e < 0 or e - off > 80: return None
    s = d[off:e]
    if not all(32 <= c < 127 for c in s): return None
    return s.decode('latin1')

def parse_model(d, off):
    if off + 34 > len(d): return None
    w = struct.unpack_from("<17H", d, off)
    cls, ctl = cstr(d, w[10]), cstr(d, w[11])
    if not cls or not ctl: return None
    return dict(off=off, version=w[0], fl=w[1] | (w[2] << 16), ctlproc_off=w[3],
                class_style=w[5], wnd_style=w[6] | (w[7] << 16), cb_extra=w[8],
                bmp_palette=w[9], class_name=cls, control_name=ctl,
                parent=cstr(d, w[12]) if w[12] else None,
                proplist=w[13], eventlist=w[14], tail=(w[15], w[16]))

def models_at(d, off):
    """off 處為 MODEL 直接回 [model]；為 MODELINFO {ver, far ptr array} 回 array models。"""
    m = parse_model(d, off)
    if m and m['version'] in (0x100, 0x200, 0x300):
        return [m], 'MODEL'
    if off + 6 <= len(d):
        ver, arr = struct.unpack_from("<HH", d, off)
        if ver in (0x100, 0x200, 0x300) and arr and arr + 4 <= len(d):
            models = []; p = arr
            while p + 4 <= len(d) and len(models) < 64:
                moff, _seg = struct.unpack_from("<HH", d, p); p += 4
                if moff == 0: break
                mm = parse_model(d, moff)
                if not mm: break
                models.append(mm)
            if models:
                return models, 'MODELINFO'
    return [], None

def parse_list(d, off, kind):
    entries = []
    if not off: return entries
    p = off; idx = 0
    while p + 2 <= len(d) and idx < 512:
        v = struct.unpack_from("<H", d, p)[0]; p += 2
        if v == 0: break
        if v >= 0x8000:
            entries.append(dict(index=idx, std_id=v - 0x10000))
        else:
            if v + 16 > len(d): break
            rw = struct.unpack_from("<8H", d, v)
            e = dict(index=idx, record_off=v, name=cstr(d, rw[0]),
                     type_code=rw[1] & 0xff, flags=rw[1] >> 8,
                     field4=rw[2], ib_data=rw[3],
                     default=rw[4] | (rw[5] << 16), enum_ptr=rw[6], enum_max=rw[7])
            if kind == 'event':
                # EVENTINFO: name, fl?, cparams?, param types ptr...
                e = dict(index=idx, record_off=v, name=cstr(d, rw[0]),
                         words=list(rw))
            entries.append(e)
        idx += 1
    return entries

def scan_models(d):
    """資料段掃描 MODEL（無 VBGetModelInfo 匯出時 fallback，推定）。"""
    out = []
    for off in range(0, len(d) - 34, 2):
        m = parse_model(d, off)
        if not m or m['version'] not in (0x100, 0x200, 0x300):
            continue
        if m['cb_extra'] > 8192 or not m['proplist']:
            continue
        props = parse_list(d, m['proplist'], 'prop')
        if len(props) < 3 or not any(p.get('name') for p in props):
            continue
        if any('name' in p and not p['name'] for p in props):
            continue
        m['props'] = props
        m['events'] = parse_list(d, m['eventlist'], 'event') if m['eventlist'] else []
        m['via'] = 'scan'; m['info_kind'] = 'MODEL(scan)'
        out.append(m)
    # dedupe same class/control/version keep first
    seen = set(); res = []
    for m in out:
        k = (m['class_name'], m['control_name'], m['version'])
        if k in seen: continue
        seen.add(k); res.append(m)
    return res

def analyze_vbx(path):
    data = open(path, 'rb').read()
    exports, description, segs, autodata = ne_exports(data)
    d = segs[autodata - 1]['data'] if 1 <= autodata <= len(segs) else b''
    result = dict(file=os.path.basename(path), description=description,
                  exports=[e[1] for e in exports if e[1]], models=[])
    for ordinal, name, seg, off, fl in exports:
        if name and name.upper() == 'VBGETMODELINFO':
            code = segs[seg - 1]['data'][off:off + 96]
            offs = modelinfo_offsets(code)
            result['getmodelinfo'] = dict(seg=seg, off=off, offsets=offs)
            seen = set()
            for ver, moff in offs:
                if moff in seen: continue
                seen.add(moff)
                models, kind = models_at(d, moff)
                for m in models:
                    m['via'] = f'ver>={ver:#x}'; m['info_kind'] = kind
                    m['props'] = parse_list(d, m['proplist'], 'prop')
                    m['events'] = parse_list(d, m['eventlist'], 'event')
                    result['models'].append(m)
    if not result['models']:
        result['models'] = scan_models(d)
        result['scan_fallback'] = True
    return result

if __name__ == '__main__':
    paths = sys.argv[1:] or sorted(glob.glob('work_v6/samples/**/*.VBX', recursive=True))
    seen = {}
    for path in paths:
        r = analyze_vbx(path)
        key = (r['file'], tuple(m['control_name'] for m in r['models']))
        print(path, r.get('getmodelinfo'), 'models', len(r['models']))
        for m in r['models']:
            props = [p.get('name') or f"std{p['std_id']}" for p in m['props']]
            events = [e.get('name') or f"std{e['std_id']}" for e in m['events']]
            print(f"  {m['via']} {m['info_kind']} ver={m['version']:#x} {m['class_name']}/{m['control_name']} parent={m['parent']} props={len(props)} events={len(events)}")
            print("    props:", props)
            print("    events:", events)
