#!/usr/bin/env python3
import collections, os, struct, sys, re
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import vb1_decoder as D
exec(open(os.path.join(HERE,"probe3.py")).read().split("tokfreq=")[0])
rt=open(RT,"rb").read(); ne=D.NEFile(rt,"VB40016")
segblob={s["index"]:ne.segment_bytes(s) for s in ne.segments}
chains={s["index"]:reloc_chains(ne,s) for s in ne.segments}
# event name strings in seg50
bb=segblob[50]
names={}
for m in re.finditer(rb"[ -~]{2,}",bb):
    names.setdefault(m.group().decode(),[]).append(m.start())
events=["Activate","Change","Click","DblClick","Deactivate","DragDrop","DragOver","DropDown","Error","GotFocus","KeyDown","KeyPress","KeyUp","LinkClose","LinkError","LinkExecute","LinkOpen","LinkNotify","Load","LostFocus","MouseMove","MouseDown","MouseUp","Paint","PathChange","PatternChange","QueryUnload","Resize","Reposition","Scroll","Unload","Validate","Initialize","Terminate","Timer"]
for e in events: print(e,[hex(x) for x in names.get(e,[])])
# find far ptr refs to seg50 string offsets in all segs via reloc chain type2 target50, word before = offset
refs=collections.defaultdict(list)
for seg,ch in chains.items():
    blob=segblob[seg]
    for pos,r in ch.items():
        if r[0]==2 and r[2]==50 and pos>=2:
            off=struct.unpack_from("<H",blob,pos-2)[0]
            refs[off].append((seg,pos-2))
for e in events:
    for off in names.get(e,[]):
        print(e,hex(off),"refs",[(s,hex(p)) for s,p in refs.get(off,[])][:20])
# dump around a Click ref
for off in names.get("Click",[]):
    for seg,pos in refs.get(off,[])[:3]:
        blob=segblob[seg]
        print(f"\nClick ref seg{seg}@{pos:#x}")
        for i in range(max(0,pos-64),min(len(blob),pos+128),16):
            words=[struct.unpack_from("<H",blob,i+2*j)[0] for j in range(8) if i+2*j+2<=len(blob)]
            print(hex(i),[hex(w) for w in words],[(hex(k-i),chains[seg][k]) for k in range(i,i+16) if k in chains[seg]])
