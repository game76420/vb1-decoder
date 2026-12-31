#!/usr/bin/env python3
# v41 B probe3: runtime data segments string/name-table dump
import collections, os, re, struct, sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import vb1_decoder as D
rt=open(os.path.join(ROOT,"work_v38/personal_src/runtime/VB40016.DLL"),"rb").read()
ne=D.NEFile(rt,"VB40016")
for seg in ne.segments:
    if seg["index"] not in (50,51,8,9,11):
        continue
    blob=ne.segment_bytes(seg)
    strs=[(m.start(),m.group().decode()) for m in re.finditer(rb"[ -~]{3,}",blob)]
    print(f"== seg{seg['index']} len={len(blob)} strings={len(strs)}")
    for off,s in strs:
        print(f" {off:5d} {off:#06x} {s!r}")
