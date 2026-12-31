import importlib.util,struct,os,collections,sys
ROOT=os.path.abspath('../..'); sys.path.insert(0,os.path.join(ROOT,'work_v40'))
from quant_v40 import plan353
s=importlib.util.spec_from_file_location('dec','vb1_decoder.py'); dec=importlib.util.module_from_spec(s); s.loader.exec_module(dec)
for crit_name,crit in [('w0=22',lambda w:w[0]==22),('w0=22&w21=fffd',lambda w:w[0]==22 and w[21]==0xfffd)]:
 bad=0
 for name,rel,ver,grp in plan353():
  if ver<2: continue
  ne=dec.NEFile(open(os.path.join(ROOT,rel),'rb').read(),name); ids=collections.Counter(); k=0
  for seg in ne.segments[2:]:
   if k and not (seg['flags']&0x0100): break
   blob=ne.segment_bytes(seg)
   for off in range(0,len(blob)-63,2):
    w=struct.unpack_from('<32H',blob,off)
    if crit(w): ids[off+2*k]+=1
   k+=1
  if any(v>1 for v in ids.values()): bad+=1
 print(crit_name,'samples with dup id',bad)
