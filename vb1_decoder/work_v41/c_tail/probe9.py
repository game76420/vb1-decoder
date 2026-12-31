exec(open('probe_wingen.py').read().split("for name,rel")[0])
ne,h,seg_data,info,counts=setup('work_v40/f_blind/samples/cica199603d2_wgnupdt4/extracted/WINGEN.EXE',3,'work_v6/runtime/VBRUN300.DLL')
for seg in (6,7,8,40):
 m=info['modules'][seg]; print(seg,'table',m['table'],'nprocs desc',len(m['procs']),'code seg procs',counts[seg])
 print([(p['desc_off'],p['code_off'],p['next_code_off'],p['words'][10]) for p in m['procs'][:8]])
# proc_recs not owner
extra=[d for d in info['proc_records'] if d not in info['desc_owner']]
print('proc_recs not owner',len(extra),extra[:20])
for d in extra: print(d,[hex(x) for x in info['proc_records'][d][7:14]])
# seg40 templates: md26250 in seg4; find id2 templates
blob=None
for res in ne.resources:
 if res['type']=='RCDATA' and res['id']==2: blob=ne.resource_bytes(res)
print('id2 len',len(blob) if blob else None)
for md in (26250,):
 pat=struct.pack('<H',md); start=0
 while True:
  o=blob.find(pat,start)
  if o<0: break
  start=o+1
  if o+8<=len(blob):
   m,size,c,dd=struct.unpack_from('<4H',blob,o)
   if size and size%2==0 and size<=16384 and c==0 and dd==30:
    print(' template md',md,'at',o,'size',size,'slots26-34',[struct.unpack_from('<H',blob,o+4+s)[0] for s in (26,28,30,32)])
