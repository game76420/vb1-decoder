import importlib.util, struct, os, collections, json
spec=importlib.util.spec_from_file_location("dec","vb1_decoder.py"); D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
ROOT=os.path.abspath("../..")
rows=json.load(open('../../work_v23/d_declare/census_after.json'))
cnt=collections.Counter()
for r in rows:
 if r['ver']==1: continue
 ne=D.NEFile(open(os.path.join(ROOT,r['rel']),'rb').read())
 if len(ne.segments)<3: continue
 seg3=ne.segment_bytes(ne.segments[2])
 proc,ext=D._vb23_scan_seg3_records(seg3,r['ver'])
 for off in range(0,len(seg3)-55,2):
  if off in ext or off in proc: continue
  w=struct.unpack_from("<28H",seg3,off)
  if (w[7]&0xFF)==0x0C and w[6] in D._VB23_EXT_W6 and w[11]==w[10]:
   cnt[w[27]]+=1
print(cnt)
