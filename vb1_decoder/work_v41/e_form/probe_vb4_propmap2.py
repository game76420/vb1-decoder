#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v41E: VB40016 seg50 全類別 propmap 提取 + 與 VB3/現行對映對照。"""
import sys, struct, re, json
sys.path.insert(0, '.')
import vb1_decoder as D
p = '../../work_v38/f_vb4/samples/XASTRO/extracted/VB40016.DLL'
ne = D.NEFile(open(p, 'rb').read()); b = ne.segment_bytes(ne.segments[49])
names = {}
for m in re.finditer(rb"[A-Za-z][A-Za-z0-9]{2,}\x00", b):
    names[m.start()] = m.group()[:-1].decode()
def desc(o):
    if not (0 <= o < len(b)-12):
        return (None, None, None)
    nm = names.get(struct.unpack_from('<H', b, o)[0])
    flags = struct.unpack_from('<H', b, o+2)[0]
    dflt = struct.unpack_from('<i', b, o+8)[0]
    return (nm, flags, dflt)
common = {}
for i in range(61):
    w = struct.unpack_from('<H', b, 0x112c + i*2)[0]
    common[-i-1] = (w,) + desc(w)
HEADERS = {  # name: header offset seg50 (probe_vb4_propmap.py)
 'Form':0x218a,'MDIForm':0x26c4,'PictureBox':0x2976,'Label':0x22f4,
 'Frame':0x2206,'CommandButton':0x2b52,'CheckBox':0x19b4,
 'OptionButton':0x2832,'ComboBox':0x1b46,'ListBox':0x24b8,
 'TextBox':0x1dce,'HScrollBar':0x2ddc,'VScrollBar':0x2db2,
 'Timer':0x2ef4,'DriveListBox':0x1c94,'DirListBox':0x1bf2,
 'FileListBox':0x1f02,'Shape':0x2e92,'Line':0x2548,'Image':0x2386,
 'Menu':0x278c,'Data':0x2c8e}
out = {}
for cls, hoff in HEADERS.items():
    name_off, win, pt, et = struct.unpack_from('<4H', b, hoff)
    assert names.get(name_off) == cls, (cls, names.get(name_off))
    props = []
    for o in range(pt, len(b), 2):
        w = struct.unpack_from('<H', b, o)[0]
        if w == 0:
            break
        code = w - 0x10000 if w >= 0x8000 else w
        if code < 0:
            doff, nm, flags, dflt = common[code]
            props.append({'pid': len(props), 'code': code, 'name': nm,
                          'desc_off': doff, 'flags': flags, 'default': dflt})
        else:
            nm, flags, dflt = desc(w)
            props.append({'pid': len(props), 'code': None, 'name': nm,
                          'desc_off': w, 'flags': flags, 'default': dflt})
    out[cls] = {'header_off': hoff, 'prop_table_off': pt,
                'event_table_off': et, 'props': props}
    vb3 = D._EXP_PROP_NAMES[3].get(cls, ())
    diffs = []
    for pr in props:
        i = pr['pid']
        v = vb3[i] if i < len(vb3) else None
        if pr['name'] != v:
            diffs.append((i, v, pr['name'], pr['code']))
    print(f"{cls}: {len(props)} props, VB3 diffs {len(diffs)}")
    for d in diffs:
        print('   pid', d)
    for pr in props:
        if pr['name'] in ('BackColor','ForeColor','BorderColor','FillColor',
                          'BorderStyle','Font','Appearance','Caption','Text'):
            print(f"   * pid{pr['pid']} {pr['name']} code={pr['code']} "
                  f"default={pr['default']:#x} flags={pr['flags']:#x}")
json.dump({'common': {str(k): v for k, v in common.items()},
           'classes': out}, open('vb4_propmap.json', 'w'),
          ensure_ascii=False, indent=1)
print('wrote vb4_propmap.json')
