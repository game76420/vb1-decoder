#!/usr/bin/env python3
import os,struct,sys,collections
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
sys.path.insert(0,os.path.dirname(__file__))
import original as D
# sample: hangem VB2, noisy VB3
for path,ver in [("work_v6/samples/vb2/hangem/HANGEM.EXE",2),("work_v6/samples/vb3/noisy-video-poker/NOISY.EXE",3),("work_v6/samples/vb3/cyberspace-crossword/3DXWD.EXE",3)]:
 data=open(os.path.join(ROOT,path),'rb').read(); ne=D.NEFile(data)
 forms,proj,gb,skip=D._vb23_parse_forms(ne,ver)
 print("\n===",path,ver,"forms",[(f["name"],f["rcdata_id"],f["controls"][:5]) for f in forms])
 magic=b"\xff\xcc\x2b\x00" if ver==2 else b"\xff\xcc\x2c\x00"
 by={f["rcdata_id"]:f for f in forms}
 for res in ne.resources:
  if res["type"]!="RCDATA": continue
  blob=ne.resource_bytes(res)
  if blob[:4]!=magic or res["id"] not in by: continue
  form=by[res["id"]]
  recs,anoms,s,a,e=D._fp_parse_vb23_record_list(blob)
  print(" form",form["name"],"recs",len(recs),"anoms",anoms[:2])
  for r in recs:
   if r["index"] is None: continue
   st=r["stream"]; info=D._fp_parse_control_stream(st,None)
   name=form["controls"][r["index"]-1] if r["index"]<=len(form["controls"]) else None
   # tail candidates: FF n at pos, pos+2+2n==len
   tails=[]
   for i in range(len(st)-1):
    if st[i]==0xFF and i+2+2*st[i+1]==len(st) and st[i+1]<=40:
     vals=[struct.unpack_from("<H",st,i+2+2*k)[0] for k in range(st[i+1])]
     tails.append((i,st[i+1],vals))
   print(f"  idx{r['index']} {name} cls={info['class_name']} cap={info['caption']!r} len={len(st)} tail={tails} last24={st[-24:].hex()}")
