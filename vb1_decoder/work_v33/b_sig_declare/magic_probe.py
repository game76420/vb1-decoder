import collections, importlib.util, os, sys
from multiprocessing import Pool
ROOT=os.path.abspath('.')
sys.path.insert(0,'work_v19/b');sys.path.insert(0,'work_v22');sys.path.insert(0,'work_v25/e_blind')
import collect as C
from collect147 import plan147
from quant_v25 import plan206
DEC=None
def init():
 global DEC
 spec=importlib.util.spec_from_file_location('dec','work_v33/b_sig_declare/vb1_decoder.py'); DEC=importlib.util.module_from_spec(spec); spec.loader.exec_module(DEC)
def one(item):
 name,rel,ver,grp=item
 try:
  data=open(os.path.join(ROOT,rel),'rb').read(); ne=DEC.NEFile(data,name)
  out=[]
  for res in ne.resources:
   if res['type']!='RCDATA' or res['length']==0: continue
   b=ne.resource_bytes(res)
   if b[:3] in (b'\xff\xcc\x2b',b'\xff\xcc\x2c'):
    out.append((res['id'],b[3],len(b),b[4] if len(b)>4 else None))
  return name,ver,out
 except Exception as e: return name,ver,repr(e)
items={}
for p in plan206():
 if p[3] in ('main31','v22blind21') and p[2] in (2,3): items[p[1]]=p
sig=set(items)
for p in plan147():
 if p[2] in (2,3): items.setdefault(p[1],p)
with Pool(4,initializer=init) as pool: rows=pool.map(one,list(items.values()))
cnt=collections.Counter(); examples=[]
for name,ver,out in rows:
 if isinstance(out,str): print('ERR',name,out); continue
 for rid,b3,ln,cntb in out:
  cnt[(ver,b3)]+=1
  if b3!=0: examples.append((name,ver,rid,b3,ln,cntb))
print(cnt)
print('nonzero examples',len(examples))
for e in examples[:60]: print(e)
