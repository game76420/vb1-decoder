import importlib.util,struct,os,collections
ROOT=os.path.abspath('../..')
s=importlib.util.spec_from_file_location('dec','vb1_decoder.py'); dec=importlib.util.module_from_spec(s); s.loader.exec_module(dec)
for rel in ['work_v16/blind_vb3/samples/FMONS342_ZIP/extracted/FMONSTER.EXE']:
 data=open(os.path.join(ROOT,rel),'rb').read(); ne=dec.NEFile(data,'x')
 for seg in ne.segments[:6]:
  blob=ne.segment_bytes(seg)
  print('seg',seg['index'],len(blob),hex(seg['flags']),'relocs',[(r['off'],r['target_seg']) for r in dec._vb23_relocations(ne,seg)])
  cnt=collections.Counter()
  for off in range(0,len(blob)-55,2):
   w=struct.unpack_from('<28H',blob,off)
   if (w[7]&0xff)==0x34 and w[20]==0x0ffe: cnt[(w[11]-off)&0xffff]+=1
  print(' proc cand',cnt.most_common())
  mds=[]
  for off in range(0,len(blob)-63,2):
   w=struct.unpack_from('<32H',blob,off)
   if w[0]==22 and w[21]==0xfffd and w[29] in (256,4352): mds.append((off,w[13],w[15]))
  print(' mds',mds[-5:])
