#!/usr/bin/env python3
import os,struct,sys,collections,json
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
sys.path.insert(0,os.path.dirname(__file__))
import original as D
for label,p in [("VB2","work_v6/runtime/VBRUN200.DLL"),("VB3","work_v6/runtime/VBRUN300.DLL")]:
 data=open(os.path.join(ROOT,p),'rb').read(); ne=D.NEFile(data)
 off=data.find(b"Enabled\x00")
 seg=[s for s in ne.segments if s['file_off']<=off<s['file_off']+s['length']][0]
 base=seg['file_off']
 def s_at(rel):
  if rel>=seg['length']: return ''
  end=data.find(b'\x00',base+rel,base+seg['length'])
  t=data[base+rel:end] if end>=0 else b''
  return t.decode() if 1<=len(t)<=40 and all(32<=c<127 for c in t) else ''
 def W(rel): return struct.unpack_from('<H',data,base+rel)[0]
 # all strings in seg
 strings={}
 for rel in range(seg['length']):
  if rel==0 or data[base+rel-1]==0:
   s=s_at(rel)
   if s and s[0].isalpha(): strings.setdefault(s,[]).append(rel)
 print(f"\n=== {label} seg{seg['index']}")
 # event-like names: print descriptors pointing to them
 evnames=[s for s in strings if s in ("Click","DblClick","DragDrop","DragOver","GotFocus","KeyDown","KeyPress","KeyUp","LostFocus","MouseDown","MouseMove","MouseUp","Change","LinkClose","LinkError","LinkExecute","LinkNotify","LinkOpen","Load","Unload","QueryUnload","Activate","Deactivate","Paint","Resize","Timer","Scroll","DropDown","PathChange","PatternChange","Error","Reposition","Validate")]
 desc_by_name={}
 for nm in sorted(evnames):
  for noff in strings[nm]:
   occ=[rel for rel in range(0,seg['length']-14,2) if W(rel)==noff]
   for o in occ:
    words=[W(o+2*t) for t in range(8)]
    # descriptor plausible: w1=nparam small, w2=bytes small
    if words[1]<=6 and words[2]<=24:
     print(f"{nm:14s} name@{noff:#x} desc@{o:#x} words="+" ".join(f"{w:04x}" for w in words))
     desc_by_name.setdefault(nm,[]).append(o)
 # find pointer arrays referencing these descs in sequence
 alldesc={o:nm for nm,os_ in desc_by_name.items() for o in os_}
 print("-- pointer arrays (runs of >=5 desc ptrs / negative commons) --")
 for rel in range(0,seg['length']-20,2):
  run=[]
  for k in range(24):
   v=W(rel+2*k)
   if v in alldesc: run.append(alldesc[v])
   elif v>=0xfff0: run.append(v-0x10000)
   else: break
  if len(run)>=6:
   print(hex(rel),run)
