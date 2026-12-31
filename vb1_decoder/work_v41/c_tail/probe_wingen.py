import importlib.util, struct, collections, os
ROOT=os.path.abspath('../..')
s=importlib.util.spec_from_file_location('dec','vb1_decoder.py'); dec=importlib.util.module_from_spec(s); s.loader.exec_module(dec)
def setup(rel,ver,rt):
 data=open(os.path.join(ROOT,rel),'rb').read(); ne=dec.NEFile(data,os.path.basename(rel))
 handlers,info,warn=dec._load_runtime(os.path.join(ROOT,rt),ver)
 code_segs=[x for x in ne.segments if x['index']>=4 and not (x['flags']&0x0100)]
 seg_data=[]
 for seg in code_segs:
  code=ne.segment_bytes(seg); insns,desync=dec._vb23_decode_segment(code,handlers,ver)
  seg_data.append({'seg':seg,'code':code,'insns':insns,'desync':desync,'procs':dec._vb23_split_procs(insns,len(code))})
 counts={d['seg']['index']:len(d['procs']) for d in seg_data}
 seg3info=dec._vb23_parse_seg3(ne,ver,counts)
 return ne,handlers,seg_data,seg3info,counts

for name,rel,ver,rt in [('WINGEN','work_v40/f_blind/samples/cica199603d2_wgnupdt4/extracted/WINGEN.EXE',3,'work_v6/runtime/VBRUN300.DLL'),
('FIGURPIC','work_v40/f_blind/samples/cica199603d1_figurpic/extracted/FIGURPIC.EXE',2,'work_v6/runtime/VBRUN200.DLL')]:
 ne,h,seg_data,info,counts=setup(rel,ver,rt)
 print('\n',name,'segs',[(d['seg']['index'],d['seg']['length'],d['seg']['flags'],len(d['procs'])) for d in seg_data])
 print('all segs',[(x['index'],x['length'],hex(x['flags'])) for x in ne.segments])
 seg3=ne.segment_bytes(ne.segments[2]); print('seg3 len',len(seg3),'proc_recs',len(info['proc_records']),'ext',len(info['ext_records']),'desc_owner',len(info['desc_owner']),'modules',[(k,v['table'],len(v['procs']),v['module_ok']) for k,v in info['modules'].items()])
 # chain replicate
 md=72
 if len(seg3)>=200:
  gw=struct.unpack_from('<32H',seg3,136)
  print('global136',gw[0],gw[13],gw[15])
  if gw[0]==22 and gw[15] not in (0,0xffff) and gw[15]+64<=len(seg3): md=gw[15]
 chain=[];seen=set()
 while md!=0xffff and md not in seen and md+64<=len(seg3):
  seen.add(md); w=list(struct.unpack_from('<32H',seg3,md))
  print(' md',md,'w0',w[0],'w13cnt',w[13],'w15next',w[15],'w21',hex(w[21]),'w29',w[29],'w11',hex(w[11]))
  if w[0]!=22 or w[21]!=0xfffd or w[29] not in (256,4352): print('  BREAK'); break
  chain.append((md,w)); md=w[15]
 print('chain mods cnt sum',sum(w[13] for m,w in chain),'seg proc sum',sum(counts.values()))
 # indirect unresolved per seg
 imap=dec._vb23_id2_indirect_map(ne,info,seg_data,dec.VB23_INDIRECT_CALL_TOKENS[ver])
 print('imap entries',len(imap))
 for d in seg_data:
  idx=d['seg']['index']; calls=[i for i in d['insns'] if i['token'] in dec.VB23_INDIRECT_CALL_TOKENS[ver]]
  un=[i for i in calls if (idx,i['operands'][1]) not in imap]
  dcalls=[i for i in d['insns'] if i['token'] in dec.VB23_DIRECT_CALL_TOKENS[ver]]
  # call_names approx desc_owner+ext
  known=set(info['desc_owner'])|set(info['ext_records'])
  dun=[i for i in dcalls if i['operands'][1] not in known]
  if calls or dun: print(' seg',idx,'procs',len(d['procs']),'indirect',len(calls),'unres',len(un),'slots',collections.Counter(i['operands'][1] for i in un).most_common(8),'direct_unres',len(dun),collections.Counter(i['operands'][1] for i in dun).most_common(5))

print('\n--- WINGEN descriptor segments ---')
ne,h,seg_data,info,counts=setup('work_v40/f_blind/samples/cica199603d2_wgnupdt4/extracted/WINGEN.EXE',3,'work_v6/runtime/VBRUN300.DLL')
for si in (2,3,4):
 seg=ne.segments[si]; blob=ne.segment_bytes(seg)
 print('seg idx',seg['index'],'len',len(blob),'relocs',dec._vb23_relocations(ne,seg)[:5],'nrel',len(dec._vb23_relocations(ne,seg)))
 pr,er=dec._vb23_scan_seg3_records(blob,3); print(' proc_recs',len(pr),'ext',len(er),'range', (min(pr),max(pr)) if pr else None)
 # module desc candidates w0=22 w21=fffd
 mds=[]
 for off in range(0,len(blob)-63,2):
  w=struct.unpack_from('<32H',blob,off)
  if w[0]==22 and w[21]==0xfffd and w[29] in (256,4352): mds.append((off,w[13],w[15]))
 print(' md candidates',len(mds),mds[:60])
