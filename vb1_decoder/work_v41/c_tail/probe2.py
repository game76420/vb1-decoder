import importlib.util,struct,os,collections
ROOT=os.path.abspath('../..')
s=importlib.util.spec_from_file_location('dec','vb1_decoder.py'); dec=importlib.util.module_from_spec(s); s.loader.exec_module(dec)
rel='work_v40/f_blind/samples/cica199603d2_wgnupdt4/extracted/FMONSTER.EXE'
data=open(os.path.join(ROOT,rel),'rb').read(); ne=dec.NEFile(data,'FMONSTER.EXE')
for si in (2,3,4):
 seg=ne.segments[si]; blob=ne.segment_bytes(seg)
 print('seg',seg['index'],'relocs',[(r['off'],r['target_seg']) for r in dec._vb23_relocations(ne,seg)])
 for r in dec._vb23_relocations(ne,seg)[:3]:
  table=r['off']-38
  for i in range(3):
   w=struct.unpack_from('<28H',blob,table+i*56)
   print('  tgt',r['target_seg'],'table',table,'i',i,'w7',hex(w[7]),'w10',w[10],'w11',w[11],'w12code',w[12],'w13',w[13],'w18next',w[18],'w19',w[19],'w20',hex(w[20]))
 # scan variant criteria
 cnt=collections.Counter()
 for off in range(0,len(blob)-55,2):
  w=struct.unpack_from('<28H',blob,off)
  if (w[7]&0xff)==0x34 and w[20]==0x0ffe: cnt[(w[11]-off)&0xffff]+=1
 print('  w7/w20 cand w11-off',cnt.most_common(5))
