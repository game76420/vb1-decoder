#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v41E: VBRUN100/200/300 propmap 靜態提取（同 VB40016 結構假設驗證）。"""
import sys, struct, re
sys.path.insert(0, '.')
import vb1_decoder as D
for label, p in [('VB1','../../work_v3/orig/vbrun100.dll'),
                 ('VB2','../../work_v6/runtime/VBRUN200.DLL'),
                 ('VB3','../../work_v6/runtime/VBRUN300.DLL')]:
    data = open(p, 'rb').read(); ne = D.NEFile(data)
    print(label, len(data), 'segs', len(ne.segments))
    for s in ne.segments:
        if s['is_code']:
            continue
        b = ne.segment_bytes(s)
        names = {}
        for m in re.finditer(rb"[A-Za-z][A-Za-z0-9]{2,}\x00", b):
            names.setdefault(m.start(), m.group()[:-1].decode())
        hits = {n:o for o,n in names.items() if n in ('BackColor','ForeColor','BorderStyle','Label','Form')}
        print(' data seg', s['index'], len(b), hits)
        # common table: runs of descriptor ptrs
        def dn(o):
            return names.get(struct.unpack_from('<H', b, o)[0]) if 0 <= o < len(b)-1 else None
        words = [struct.unpack_from('<H', b, o)[0] for o in range(0, len(b)-1, 2)]
        run = []
        for i, w in enumerate(words):
            if dn(w) and w > 0x800:
                run.append((i*2, w, dn(w)))
            else:
                if len(run) >= 20:
                    print('  descptr run @', hex(run[0][0]), len(run),
                          [n for _,_,n in run])
                    for j,(o,w,n) in enumerate(run):
                        if n in ('BackColor','ForeColor','BorderStyle','Appearance'):
                            dflt = struct.unpack_from('<i', b, w+8)[0]
                            print(f'    code {-j-1} {n} desc@{w:#x} default={dflt:#x}')
                run = []

# VB2/VB3 per-class codes for color/border/font
for label, p, segidx, common_off in [
        ('VB2','../../work_v6/runtime/VBRUN200.DLL',94,0x1410),
        ('VB3','../../work_v6/runtime/VBRUN300.DLL',99,0x164e)]:
    ne = D.NEFile(open(p,'rb').read()); b = ne.segment_bytes(ne.segments[segidx])
    names = {}
    for m in re.finditer(rb"[A-Za-z][A-Za-z0-9]{2,}\x00", b):
        names.setdefault(m.start(), m.group()[:-1].decode())
    def desc(o):
        nm = names.get(struct.unpack_from('<H', b, o)[0]) if 0 <= o < len(b)-1 else None
        dflt = struct.unpack_from('<i', b, o+8)[0] if 0 <= o < len(b)-12 else None
        return nm, dflt
    common = {}
    for i in range(30):
        w = struct.unpack_from('<H', b, common_off+i*2)[0]
        common[-i-1] = (w,) + desc(w)
    CLASSES = ['Form','PictureBox','Label','Frame','CommandButton','CheckBox',
     'OptionButton','ComboBox','ListBox','TextBox','Timer','Shape','Line',
     'Image','Menu','Data','DriveListBox','DirListBox','FileListBox',
     'HScrollBar','VScrollBar']
    print(label, 'per-class')
    for o in range(0x800, len(b)-16, 2):
        w0,w1,w2,w3 = struct.unpack_from('<4H', b, o)
        nm = names.get(w0)
        if nm not in CLASSES or w0 > 0x2000:
            continue
        # prop table plausible
        if not (0x800 < w2 < len(b)):
            continue
        seq = []
        ok = True
        for oo in range(w2, min(w2+200, len(b)), 2):
            w = struct.unpack_from('<H', b, oo)[0]
            if w == 0:
                break
            seq.append(w)
        else:
            ok = False
        if not ok or not (3 <= len(seq) <= 80):
            continue
        props = []
        for w in seq:
            code = w-0x10000 if w >= 0x8000 else w
            if code < 0:
                props.append(common.get(code, (None,None,None))[1])
            else:
                props.append(desc(w)[0])
        if props[:2] not in (['Caption','Name'],['Name','Index'],['Name','BackColor']):
            continue
        print(f' {nm} header@{o:#x} props={len(seq)}')
        for i,w in enumerate(seq):
            code = w-0x10000 if w >= 0x8000 else w
            if props[i] in ('BackColor','ForeColor','BorderStyle','BorderColor','FillColor'):
                dflt = common[code][2] if code < 0 else desc(w)[1]
                print(f'   pid{i} {props[i]} code={code if code<0 else None} default={dflt:#x}')
