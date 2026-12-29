import json, collections
rows=json.load(open('../../work_v23/d_declare/census_after.json'))
for name in ('ViaPrint','WallpaperManager','BubbleChart'):
 r=[x for x in rows if x['name']==name][0]; pool=r['declare_pool']; start=pool['pool_start']
 print('\n==',name,'pool_start',start)
 for rec in pool['records']: print(rec,'sym',90+rec['off']-start)
 print('ext w23/w20/nargs',[(e['desc_off'],e['w23'],e['w20'],e['nargs'],e['frame_bytes']) for e in r['ext_descriptors']])
# quant new mapping
tot=collections.Counter()
for r in rows:
 if r['ver']==1 or not r.get('declare_pool'): continue
 pool=r['declare_pool']; start=pool['pool_start']
 byw23=collections.defaultdict(list)
 for e in r['ext_descriptors']: byw23[e['w23']].append(e)
 dll_by_sym={90+rec['off']-start:rec['name'] for rec in pool['records'] if rec['is_dll'] or '.' in rec['name']}
 for rec in pool['records']:
  if rec['is_dll']: continue
  sym=90+rec['off']-start; es=byw23.get(sym,[])
  tot['funcs']+=1; tot[f"funcs_v{r['ver']}"]+=1
  if es:
   tot['matched']+=1; tot[f"matched_v{r['ver']}"]+=1
   nargs={e['nargs'] for e in es if e['nargs'] is not None}
   if len(nargs)==1: tot['nargs_known']+=1; tot[f"nargs_v{r['ver']}"]+=1
   if len(nargs)>1: tot['nargs_conflict']+=1; print('conflict',r['name'],rec['name'],nargs)
   if any(e['w20'] in dll_by_sym for e in es): tot['dll_w20']+=1
print(tot)
