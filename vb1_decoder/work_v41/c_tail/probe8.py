exec(open('probe_wingen.py').read().split("for name,rel")[0])
ne,h,seg_data,info,counts=setup('work_v40/f_blind/samples/cica199603d2_wgnupdt4/extracted/WINGEN.EXE',3,'work_v6/runtime/VBRUN300.DLL')
print('modules',sorted(info['modules'].keys()))
for d in (6976,9896,8104):
 print(d,'owner',info['desc_owner'].get(d),'proc_rec',d in info['proc_records'],'ext',d in info['ext_records'])
 blob=ne.segment_bytes(ne.segments[2]); w=struct.unpack_from('<28H',blob,d)
 print(' words',[hex(x) for x in w])
# seg40 indirect templates
imap=dec._vb23_id2_indirect_map(ne,info,seg_data,dec.VB23_INDIRECT_CALL_TOKENS[3])
print('seg40 imap',sorted((s,v) for (sg,s),v in imap.items() if sg==40))
print('seg40 module',info['modules'].get(40))
# replicate templates for seg40 md
# chain
mds=[]; md=72
while md!=0xffff and md in info['md_records']:
 w=info['md_records'][md]; mds.append((md,w[13])); md=w[15]
print('md chain',mds)
