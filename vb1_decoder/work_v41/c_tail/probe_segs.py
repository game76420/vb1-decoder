import importlib.util,os,sys,collections,json
ROOT=os.path.abspath('../..'); sys.path.insert(0,os.path.join(ROOT,'work_v40')); sys.path.insert(0,os.path.join(ROOT,'work_v19','b'))
from quant_v40 import plan353
s=importlib.util.spec_from_file_location('dec','vb1_decoder.py'); dec=importlib.util.module_from_spec(s); s.loader.exec_module(dec)
pat=collections.Counter(); multi=[]
for name,rel,ver,grp in plan353():
 try:
  data=open(os.path.join(ROOT,rel),'rb').read(); ne=dec.NEFile(data,name)
 except Exception as e: pat[('err',repr(e)[:40])]+=1; continue
 segs=ne.segments
 # consecutive data (0x100) from index3
 k=0
 for seg in segs[2:]:
  if seg['flags']&0x0100: k+=1
  else: break
 pat[(ver,k,len(segs))]+=1
 if k>1: multi.append((name,ver,grp,k,[(x['index'],x['length'],hex(x['flags'])) for x in segs[:8]]))
print(pat.most_common(20))
for m in multi: print(m)
