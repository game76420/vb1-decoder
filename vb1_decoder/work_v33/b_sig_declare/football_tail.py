import importlib.util, sys, struct
sys.path.insert(0,'work_v19/b'); import collect as C
spec=importlib.util.spec_from_file_location('dec','work_v33/b_sig_declare/vb1_decoder.py'); DEC=importlib.util.module_from_spec(spec); spec.loader.exec_module(DEC)
data=open('work_v22/c_blind/samples/FootSteps10/extracted/FOOTBALL.EXE','rb').read()
ne=DEC.NEFile(data,'FOOTBALL.EXE')
forms,proj,blob,skip=DEC._vb23_parse_forms(ne,2)
print(forms,skip)
for res in ne.resources:
 if res['type']=='RCDATA':
  b=ne.resource_bytes(res); print(res, b[:16].hex())
  if b[:4]==b'\xff\xcc\x2b\x00':
   best,anoms,s,a,e=DEC._fp_parse_vb23_record_list(b)
   print(' records',len(best),'s',s,'anoms',anoms)
   for r in best:
    tail=DEC._vb23_tail_entries(r['stream'])
    print('  idx',r['index'],'arr',r.get('array_index'),'off',r['off'],'streamlen',len(r['stream']),'tail',tail,'streamtail',r['stream'][-60:].hex())
