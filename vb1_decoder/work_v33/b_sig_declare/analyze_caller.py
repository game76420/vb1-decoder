import json, collections
rows=json.load(open('work_v33/b_sig_declare/census_v33.json'))
procs=[p for r in rows for p in r.get('procs',[])]
inc=[p for p in procs if not p['full']]
print('inc caller_seq sites',collections.Counter(len(p['caller_seq']) for p in inc))
print('inc with call_nargs',sum(1 for p in inc if p['call_nargs']))
# marker mnemonics in caller seqs of inc vs GT full
MARK={'LOAD_LOCAL_VARIANT_ADDR','DIM_LOCAL','DIM_LOCAL_C','SINGLE_ARG_FRAME','SINGLE_ARG_FRAME_B','DOUBLE_ARG_FRAME','DOUBLE_ARG_FRAME_B','STORE_LOCAL_ADDR','ARG_FRAME_STORE','LOAD_DESC_FARREF','ARG_FRAME_STORE_C','LOAD_DESC_INIT','ARG_FRAME_CALL_B','VARIANT_DISPATCH','SINGLE_TO_STACK','STRING_OP','LOAD_GLOBAL_VALUE','LOAD_DESC_C','PUSH_LOCAL_ADDR','LOAD_ADDR','LOAD_DESC_ADDR','LOAD_LOCAL_ADDR','LOAD_GLOBAL_ADDR','LOAD_LOCAL_ADDR_C','LOAD_GLOBAL_ADDR_C','LOAD_ARRAY_ELEM_ADDR_B','ARG_FRAME_STORE_B'}
for label,ps in [('inc',inc),('full',[p for p in procs if p['full']])]:
 c=collections.Counter()
 for p in ps:
  for cs in p['caller_seq']:
   for m in cs['seq']:
    if 'ADDR' in m or 'ARG_FRAME' in m or m in MARK: c[m]+=1
 print(label,c.most_common())
# GT validation expanded: full procs, segmentable marker count==nargs using v32 marker extraction replicated roughly from seq
# Instead print caller seq examples for inc no-layer-ish (nparam4 frame16 no access, with callers)
n=0
for p in inc:
 if p['caller_seq'] and not p['by_frame']:
  print(p['sample'],p['name'],'n',p['nparam'],'frame',p['frame'],'call',p['call_nargs'],[cs['seq'] for cs in p['caller_seq'][:2]])
  n+=1
  if n>15: break
