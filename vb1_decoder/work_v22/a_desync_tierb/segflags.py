import os,sys,collections,json
ROOT=os.path.abspath("."); sys.path.insert(0,ROOT); sys.path.insert(0,"work_v21")
import vb1_decoder as D
from collect126 import plan126
plan=plan126()
handlers={}
for ver in (2,3):
 rt=open(f"work_v6/runtime/VBRUN{ver}00.DLL",'rb').read(); handlers[ver]=D.Vb23Handler(rt,ver)
rows=[]
for name,path,ver,group in plan:
 if ver==1: continue
 data=open(path,'rb').read(); ne=D.NEFile(data,name)
 for seg in ne.segments:
  if seg['index']<4: continue
  code=ne.segment_bytes(seg); ins,ds=D._vb23_decode_segment(code,handlers[ver],ver)
  procs=D._vb23_split_procs(ins,len(code))
  rows.append(dict(sample=name,ver=ver,seg=seg['index'],flags=seg['flags'],length=len(code),
                   insns=len(ins),desync=ds,procs=len(procs),
                   endproc_ok=sum(p['endproc_ok'] for p in procs)))
json.dump(rows,open('work_v22/a_desync_tierb/segflags.json','w'))
by=collections.Counter((r['ver'],hex(r['flags'])) for r in rows)
print("flag combos",by.most_common())
print("segs",len(rows),"desync",sum(r['desync'] is not None for r in rows))
for r in rows:
 if r['flags']&0x100==0 or r['desync'] is not None:
  print(r)
