#!/usr/bin/env python3
import collections, os, struct, sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import vb1_decoder as D
exec(open(os.path.join(HERE,"probe3.py")).read().split("tokfreq=")[0])
# VB3 order, plus aliases
orders=dict(D._VB23_STD_EVENTS[3])
orders["DriveListBox"]=orders["DriveListBox"]; orders["DirListBox"]=orders["DirListBox"]; orders["FileListBox"]=orders["FileListBox"]
# TextBox runtime array order
textbox_rt=['Click','DblClick','DragDrop','DragOver','GotFocus','KeyDown','KeyPress','KeyUp','LostFocus','MouseDown','MouseMove','MouseUp','LinkError','LinkOpen','LinkClose','LinkNotify','Change']
cc=collections.Counter(); examples=collections.defaultdict(list)
for name,rel in SAMPLES:
    ne=D.NEFile(open(os.path.join(ROOT,rel),"rb").read(),name)
    procs,segblob=all_procs(ne); chains={s["index"]:reloc_chains(ne,s) for s in ne.segments}
    thunk_at={(p["thunk_segment"],p["thunk_offset"]):p for p in procs}
    for d in D._vb4_parse_descriptors(ne):
        cls=D._FP_CLASS_NAMES.get((d["guid_byte"]-0x1A)//8 if d["guid_byte"]>=0x1A else -1)
        for h in d["handlers"]:
            r=chains[d["segment"]].get(d["off"]+30+h["slot"]+2)
            p=thunk_at.get((r[2],h["stub_off"])) if r else None
            if not p: continue
            idx=(h["slot"]-10)//4; argc=(p["dw"][0]-4)//4
            for label,order in (("vb3",orders.get(cls,[])),("textbox_rt",textbox_rt if cls=="TextBox" else [])):
                if idx<len(order):
                    ev=order[idx]; npar=len(D._VB23_EVENT_PARAM_TYPES.get(ev,[]))
                    # control array Index param adds 1
                    cc[(label,cls,ev,idx,argc,npar,argc==npar or argc==npar+1)]+=1
                    if not (argc==npar or argc==npar+1) and len(examples[(label,cls,ev)])<3:
                        examples[(label,cls,ev)].append((name,argc,npar,p["dw"]))
for k,v in sorted(cc.items()):
    print(k,v,examples.get(k[:3],[]) if not k[6] else "")
print("vb3 match",sum(v for k,v in cc.items() if k[0]=="vb3" and k[6]),"/",sum(v for k,v in cc.items() if k[0]=="vb3"))
print("textbox_rt match",sum(v for k,v in cc.items() if k[0]=="textbox_rt" and k[6]),"/",sum(v for k,v in cc.items() if k[0]=="textbox_rt"))
# cx16384 vs typelib public procs
for name,rel in SAMPLES:
    rep=D.analyze(os.path.join(ROOT,rel),RT)
    ne=D.NEFile(open(os.path.join(ROOT,rel),"rb").read(),name)
    procs,_=all_procs(ne)
    print(name,"cx16384",sum(p["cx"]==16384 for p in procs),"public_entries",rep["public_member_entries"],"events",len(rep["events"]))
