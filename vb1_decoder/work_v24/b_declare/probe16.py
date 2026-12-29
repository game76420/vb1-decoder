import importlib.util, struct, os, json
spec=importlib.util.spec_from_file_location("dec","vb1_decoder.py"); D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
ROOT=os.path.abspath("../..")
rows=json.load(open('../../work_v23/d_declare/census_after.json'))
r=[x for x in rows if x['name']=='WallpaperManager'][0]
ne=D.NEFile(open(os.path.join(ROOT,r['rel']),'rb').read())
seg3=ne.segment_bytes(ne.segments[2])
for target in (353,427,438):
 for off in range(0,len(seg3)-55,2):
  w=struct.unpack_from("<28H",seg3,off)
  if w[23]==target: print(target,'desc at',off,list(w))
