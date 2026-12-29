import json,collections
rows=json.load(open('../../work_v23/d_declare/census_after.json'))
for name in ('Spades27','FS.EXE','NOISY.EXE'):
 r=[x for x in rows if x['name']==name][0]
 print('\n==',name)
 print('POOL:', [(d['name'],d['link']) for d in r['declares']])
 print('EXT desc_off order:')
 for i,e in enumerate(r['ext_descriptors']):
   print(i, e['desc_off'],'mod',e['w10_module_base'],'w12',e['w12'],'w20',e['w20'],'w23',e['w23'],'ret',e['return_type_code'],'nargs',e['nargs'],'frame',e['frame_bytes'],'calls',e['call_sites'],'linkname',e['name'])
