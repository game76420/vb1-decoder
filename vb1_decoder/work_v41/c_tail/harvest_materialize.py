import importlib.util,os,sys,collections
ROOT=os.path.abspath('../..'); sys.path.insert(0,os.path.join(ROOT,'work_v40')); sys.path.insert(0,os.path.join(ROOT,'work_v19','b'))
from quant_v40 import plan353
import collect as C
s=importlib.util.spec_from_file_location('dec','vb1_decoder.py'); dec=importlib.util.module_from_spec(s); s.loader.exec_module(dec)
handlers={}
ctx=collections.Counter(); prev=collections.Counter(); samples=collections.Counter()
for name,rel,ver,grp in plan353():
 if ver<2: continue
 if ver not in handlers: handlers[ver]=dec._load_runtime(os.path.join(ROOT,C.RT[ver]),ver)[0]
 data=open(os.path.join(ROOT,rel),'rb').read(); ne=dec.NEFile(data,name)
 tok=0x66ce if ver==2 else 0x740a
 for seg in ne.segments:
  if seg['index']<4 or (seg['flags']&0x0100): continue
  insns,desync=dec._vb23_decode_segment(ne.segment_bytes(seg),handlers[ver],ver)
  for i,ins in enumerate(insns):
   if ins['token']==tok:
    samples[name]+=1
    ctx[insns[i+1]['mnemonic'] if i+1<len(insns) else None]+=1
    prev[insns[i-1]['mnemonic'] if i else None]+=1
print('samples',samples)
print('next',ctx.most_common())
print('prev',prev.most_common())
