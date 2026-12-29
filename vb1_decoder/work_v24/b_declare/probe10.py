import importlib.util, struct, os, collections
spec=importlib.util.spec_from_file_location("dec","vb1_decoder.py"); D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
ROOT=os.path.abspath("../..")
for rel,ver in [("work_v22/c_blind/samples/Spades27/extracted/SPADES.EXE",3),("work_v6/samples/vb3/noisy-video-poker/NOISY.EXE",3),("work_v6/samples/vb2/four-seasons/FS.EXE",2)]:
 ne=D.NEFile(open(os.path.join(ROOT,rel),'rb').read())
 blob=None
 for r in ne.resources:
  if r['type']=='RCDATA' and r['id']==2: blob=ne.resource_bytes(r)
 seg3=ne.segment_bytes(ne.segments[2])
 proc,ext=D._vb23_scan_seg3_records(seg3,ver)
 print('\n',rel,'blob',len(blob),'seg3',len(seg3),'ext',len(ext))
 # module desc chain
 md=72; mods=[]
 while md!=0xFFFF and md+64<=len(seg3):
  w=struct.unpack_from("<32H",seg3,md)
  if w[0]!=22: break
  mods.append((md,w)); md=w[15]
 print('mods',[(m,w[2],w[5],w[13]) for m,w in mods])
 # templates in blob
 for m,w in mods:
  pat=struct.pack("<H",m); start=0; found=[]
  while True:
   o=blob.find(pat,start)
   if o<0: break
   start=o+1
   if o+8<=len(blob):
    mm,size,c,d=struct.unpack_from("<4H",blob,o)
    if size and size%2==0 and c==0 and d==30 and o+4+size<=len(blob): found.append((o,size))
  if found: print(' template md',m,found)
 # ext w12 max per module
 bymod=collections.defaultdict(list)
 for off,w in ext.items(): bymod[w[10]].append(w[12])
 print('ext w12 ranges',{k:(min(v),max(v),len(v)) for k,v in bymod.items()})
