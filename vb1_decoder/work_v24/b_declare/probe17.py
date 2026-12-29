# scan all 147 samples seg3 for ext-like records missed
import importlib.util, struct, os, sys, collections, json
spec=importlib.util.spec_from_file_location("dec","vb1_decoder.py"); D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
ROOT=os.path.abspath("../..")
rows=json.load(open('../../work_v23/d_declare/census_after.json'))
cnt=collections.Counter(); ex=[]
for r in rows:
 if r['ver']==1: continue
 try: ne=D.NEFile(open(os.path.join(ROOT,r['rel']),'rb').read())
 except Exception as e: continue
 if len(ne.segments)<3: continue
 seg3=ne.segment_bytes(ne.segments[2])
 proc,ext=D._vb23_scan_seg3_records(seg3,r['ver'])
 pool=r.get('declare_pool')
 syms=set()
 if pool:
  syms={90+rec['off']-pool['pool_start'] for rec in pool['records']}
 for off in range(0,len(seg3)-55,2):
  if off in ext or off in proc: continue
  w=struct.unpack_from("<28H",seg3,off)
  if (w[7]&0xFF)==0x0C and w[6] in D._VB23_EXT_W6 and w[11]==w[10] and w[23] in syms:
   cnt[(w[27],w[18],w[26])]+=1; ex.append((r['name'],off,w[23],w[27],w[18],w[26],w[20]))
print(cnt); print(ex[:40],len(ex))
