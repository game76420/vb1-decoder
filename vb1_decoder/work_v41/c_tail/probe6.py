import importlib.util,struct,os,collections,sys
ROOT=os.path.abspath('../..'); sys.path.insert(0,os.path.join(ROOT,'work_v40'))
from quant_v40 import plan353
s=importlib.util.spec_from_file_location('dec','vb1_decoder.py'); dec=importlib.util.module_from_spec(s); s.loader.exec_module(dec)
# check self-ref record map dup across all VB2/3 samples (fast-ish)
bad=0; tot=0
for name,rel,ver,grp in plan353():
 if ver<2: continue
 data=open(os.path.join(ROOT,rel),'rb').read(); ne=dec.NEFile(data,name)
 ids=collections.Counter(); k=0
 for seg in ne.segments[2:]:
  if k and not (seg['flags']&0x0100): break
  blob=ne.segment_bytes(seg)
  for off in range(0,len(blob)-55,2):
   w=struct.unpack_from('<28H',blob,off)
   if w[11]==off+2*k+1: ids[off+2*k]+=1
  k+=1
 tot+=1
 d=sum(1 for v in ids.values() if v>1)
 if d: bad+=1; print(name,'dup self-ref ids',d,'total',len(ids))
print('samples',tot,'with dup',bad)
