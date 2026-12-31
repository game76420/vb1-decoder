#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v41E probe: VB40016.DLL seg50 類別 propmap 靜態提取（只靜態不執行）。
類別 header: [name_off][winclass_off][prop_table][event_table]...
prop_table: u16 陣列 index=串流 pid, 0 結尾; 負值=共通代碼
(共通表 seg50:0x112c, index=-code-1), 正值=inline 描述子 offset
(描述子 [name_off][flags][...][default i32 @+8])。"""
import sys, struct, re, json, hashlib
sys.path.insert(0, '.')
import vb1_decoder as D
ROOT = '../..'
p = ROOT + '/work_v38/f_vb4/samples/XASTRO/extracted/VB40016.DLL'
data = open(p, 'rb').read()
print('dll', len(data), hashlib.sha256(data).hexdigest())
ne = D.NEFile(data)
b = ne.segment_bytes(ne.segments[49])   # seg50
names = {}
for m in re.finditer(rb"[A-Za-z][A-Za-z0-9]{2,}\x00", b):
    names[m.start()] = m.group()[:-1].decode()
def desc_name(o):
    return names.get(struct.unpack_from('<H', b, o)[0]) if 0 <= o < len(b)-1 else None
# common table
common = []
for o in range(0x112c, 0x112c + 80*2, 2):
    w = struct.unpack_from('<H', b, o)[0]
    common.append((w, desc_name(w)))
    if w == 0:
        break
print('common table len', len(common))
for i, (w, n) in enumerate(common):
    dflt = struct.unpack_from('<i', b, w+8)[0] if w else None
    print(f'  code {-i-1:4d} desc@{w:#06x} {n} default={dflt:#x}' if dflt is not None else f'  code {-i-1} {w:#x} {n}')
CLASSES = ['Form','MDIForm','PictureBox','Label','Frame','CommandButton',
 'CheckBox','OptionButton','ComboBox','ListBox','TextBox','HScrollBar',
 'VScrollBar','Timer','DriveListBox','DirListBox','FileListBox','Shape',
 'Line','Image','Menu','Data']
name_off = {n: o for o, n in names.items() if n in CLASSES and o < 0x400}
print('class name offsets', name_off)
def table_ok(off):
    if not (0x1000 < off < len(b)):
        return None
    seq = []
    for o in range(off, min(off+240, len(b)), 2):
        w = struct.unpack_from('<H', b, o)[0]
        if w == 0:
            return seq if len(seq) >= 3 else None
        seq.append(w)
    return None
headers = {}
for o in range(0x1000, len(b)-16, 2):
    w0, w1, w2, w3 = struct.unpack_from('<4H', b, o)
    nm = names.get(w0)
    if nm in CLASSES and w0 < 0x400:
        pt, et = table_ok(w2), table_ok(w3)
        if pt and et:
            headers.setdefault(nm, []).append((o, w1, w2, w3, len(pt), len(et)))
for nm in CLASSES:
    print(nm, [(hex(o), hex(w1), hex(w2), hex(w3), lp, le)
               for o, w1, w2, w3, lp, le in headers.get(nm, [])])
