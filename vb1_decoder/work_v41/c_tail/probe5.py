import importlib.util,struct,os,collections
ROOT=os.path.abspath('../..')
s=importlib.util.spec_from_file_location('dec','vb1_decoder.py'); dec=importlib.util.module_from_spec(s); s.loader.exec_module(dec)
for rel,ver in [('work_v40/f_blind/samples/cica199603d2_wgnupdt4/extracted/WINGEN.EXE',3),('work_v16/blind_vb3/samples/FMONS342_ZIP/extracted/FMONSTER.EXE',3)]:
 data=open(os.path.join(ROOT,rel),'rb').read(); ne=dec.NEFile(data,'x')
 want=0x0ffe
 ids=collections.Counter(); extids=collections.Counter(); mdids=collections.Counter()
 k=0
 for seg in ne.segments[2:]:
  if not (seg['flags']&0x0100): break
  blob=ne.segment_bytes(seg)
  for off in range(0,len(blob)-55,2):
   w=struct.unpack_from('<28H',blob,off)
   if w[11]==off+2*k+1 and (w[7]&0xff)==0x34 and w[20]==want: ids[off+2*k]+=1
   elif (w[7]&0xff)==0x0c and w[27] in (0x100,0x102) and w[6] in dec._VB23_EXT_W6 and w[11]==w[10]: extids[off+2*k]+=1
  for off in range(0,len(blob)-63,2):
   w=struct.unpack_from('<32H',blob,off)
   if w[0]==22 and w[21]==0xfffd and w[29] in (256,4352): mdids[off+2*k]+=1
  k+=1
 print(rel,'desc segs',k,'proc ids',len(ids),'dup',sum(1 for v in ids.values() if v>1),'ext',len(extids),'ext dup',sum(1 for v in extids.values() if v>1),'md',len(mdids),'md dup',sum(1 for v in mdids.values() if v>1),'overlap proc/ext',len(set(ids)&set(extids)))
