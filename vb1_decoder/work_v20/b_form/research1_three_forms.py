#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""任務1：3張VB1表單無循序起點根因。只靜態讀取。"""
import os, sys, struct, re, json
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'))
sys.path.insert(0,ROOT)
import vb1_decoder as D

SAMPLES=[
 ('JREHomeInventory','work_v15/blind/samples/JREHOME_ZIP/extracted/JREHOME.EXE','JREABOUT'),
 ('WinCraps','work_v16/blind_vb1/samples/win3_WINCRAPS/extracted/CRAPS.EXE','aboutfrm'),
 ('CSChange','work_v15/blind/samples/CSCHANGE_ZIP/extracted/CSCHANGE.EXE','Form1'),
]
def hexdump(b,base=0):
    out=[]
    for i in range(0,len(b),16):
        chunk=b[i:i+16]
        out.append(f"{base+i:04x}: {' '.join(f'{c:02x}' for c in chunk):48}  {''.join(chr(c) if 32<=c<127 else '.' for c in chunk)}")
    return '\n'.join(out)

for name,rel,want in SAMPLES:
    exe=os.path.join(ROOT,rel)
    data=open(exe,'rb').read()
    ne=D.NEFile(data,os.path.basename(exe))
    print('='*80); print(name,rel,len(data), 'NEFile?',ne)
    # find class for NE parsing: inspect analyze helpers
    # Use internal: search symbols
    if ne is None:
        print([x for x in dir(D) if 'NE' in x or 'ne_' in x.lower()][:50])
        continue
    print(ne.summary())
    for res in ne.resources:
        if res['type']!='RCDATA': continue
        blob=ne.resource_bytes(res)
        if blob[:2]!=b'\x23\xcc': continue
        parsed=D._fp_parse_vb1_form(blob)
        print(f"-- RCDATA id={res['id']} len={len(blob)} name={parsed['name']} cap={parsed['caption']!r} geom={parsed['geometry']} controls={len(parsed['controls'])} area_end={parsed['area_end']} tree={parsed['tree_source']}")
        if parsed['name']!=want: continue
        ln=blob[14]; print(' namelen',ln,'head_start',15+ln)
        print(' header u32@5',struct.unpack_from('<I',blob,5)[0],'+9=',struct.unpack_from('<I',blob,5)[0]+9,'u16@5',struct.unpack_from('<H',blob,5)[0])
        print(' header bytes',blob[:32].hex(' '))
        print(hexdump(blob[:min(len(blob),512)]))
        if len(blob)>512:
            print('... tail ...'); print(hexdump(blob[-256:],len(blob)-256))
        # strings
        strs=re.findall(rb'[\x20-\x7e]{3,}',blob)
        print(' strings:',[s.decode() for s in strs[:80]])
        # FF positions
        ffs=[i for i,c in enumerate(blob) if c==0xFF]
        print(' FF count',len(ffs),'positions',ffs[:100])
        for i in ffs:
            rec=D._fp_vb1_record_at(blob,i,parsed['area_end'],parsed['geometry'])
            print(f"  FF@{i} ctx={blob[i:i+24].hex(' ')} rec={rec['marks'] if rec else None} total={rec['total'] if rec else None} ctl={rec['ctl']['name']+'/'+str(rec['ctl']['class_name']) if rec else None}")
        # seq attempt
        recs,end,comp=D._fp_vb1_seq_records(blob,parsed['area_end'],parsed['geometry'],15+ln)
        print(' seq',len(recs),end,comp)
        # form head parse details: appearance props
        print(' form appearance props',parsed['appearance']['props'],'parse_ok',parsed['appearance']['parse_ok'],parsed['appearance']['parse_error'])
        print(' pictures',parsed['pictures'])
