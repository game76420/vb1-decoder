exec(open('probe_wingen.py').read().split("for name,rel")[0])
ne,h,seg_data,info,counts=setup('work_v40/f_blind/samples/cica199603d2_wgnupdt4/extracted/WINGEN.EXE',3,'work_v6/runtime/VBRUN300.DLL')
for d in (26370,26314,27266,26426):
 print(d,'owner',info['desc_owner'].get(d),'proc',d in info['proc_records'],'ext',d in info['ext_records'])
 blob=ne.segment_bytes(ne.segments[3]); w=struct.unpack_from('<28H',blob,d-2)
 print([hex(x) for x in w])
# templates for md26250 all
blob=None
for res in ne.resources:
 if res['type']=='RCDATA' and res['id']==2: blob=ne.resource_bytes(res)
pat=struct.pack('<H',26250); start=0
while True:
 o=blob.find(pat,start)
 if o<0: break
 start=o+1
 if o+8<=len(blob):
  m,size,c,dd=struct.unpack_from('<4H',blob,o)
  if size and size%2==0 and size<=16384 and c==0 and dd==30:
   print('tpl at',o,'size',size,[struct.unpack_from('<H',blob,o+4+s)[0] for s in (26,28,30,32,74,96)])
