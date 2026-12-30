import json, collections, importlib.util
spec=importlib.util.spec_from_file_location('dec','work_v33/b_sig_declare/vb1_decoder.py'); DEC=importlib.util.module_from_spec(spec); spec.loader.exec_module(DEC)
rows=json.load(open('work_v33/b_sig_declare/census_v33.json'))
procs=[p for r in rows for p in r.get('procs',[])]
# replicate v32 marker extraction from seq mnemonics
def extract(seq, extra=None):
 out=[]
 for i,m in enumerate(seq):
  if m=='ARG_FRAME_STORE_B':
   prev=seq[i-1] if i else ''
   if prev in ('PUSH_TYPE_8004','LOAD_LOCAL_TYPED'): out.append(('Variant',False,m,prev))
   elif prev=='INT_TO_LONG': out.append(('Long',False,m,prev))
   else: out.append((None,None,m,prev))
  elif extra and m in extra:
   out.append(('CAND',None,m,seq[i-1] if i else ''))
  elif m in DEC._VB32_CALLER_MARKERS:
   t,b=DEC._VB32_CALLER_MARKERS[m]; out.append((t,b,m,seq[i-1] if i else ''))
  elif m.startswith('LOAD_LOCAL_ADDR') or m.startswith('LOAD_GLOBAL_ADDR') or m=='LOAD_ARRAY_ELEM_ADDR_B':
   out.append((None,None,m,seq[i-1] if i else ''))
 return out
full=[p for p in procs if p['full'] and p['caller_seq']]
# baseline GT marker accuracy
acc=collections.defaultdict(collections.Counter)
for p in full:
 n=len(p['types'])
 for cs in p['caller_seq']:
  if cs['nargs']!=n: continue
  mk=extract(cs['seq'])
  if len(mk)!=n: continue
  for (t,b,m,prev),gt,gtb in zip(mk,p['types'],p['byref']):
   acc[m][(t,gt)]+=1
print('-- v32 markers GT (marker->pred vs gt) --')
for m,c in sorted(acc.items()):
 tot=sum(c.values()); ok=sum(v for (t,gt),v in c.items() if t==gt)
 print(m,tot,'ok',ok,dict(c))
# candidates
cands=['LOAD_DESC_REF','LOAD_DESC_FARREF_C','LOAD_ARRAY_ELEM_ADDR','LOAD_GLOBAL_ADDR_B','ARG_FRAME_B','LOAD_DESC_STRING_FAR','LOAD_GLOBAL_STRING','LOAD_LOCAL_LONG','LOAD_DESC','GET_PROP_DESC_B','COERCE_DISPATCH_B','PUSH_STRING_INLINE','LOAD_LOCAL_SINGLE_B','LOAD_GLOBAL_WORD','LOAD_DESC_FARREF_B','STORE_DESC_STRING','LOAD_FIELD_DWORD','LOAD_GLOBAL_INT_DEREF']
for cand in cands:
 c=collections.Counter(); prevc=collections.defaultdict(collections.Counter)
 for p in full:
  n=len(p['types'])
  for cs in p['caller_seq']:
   if cs['nargs']!=n: continue
   mk=extract(cs['seq'],{cand})
   if len(mk)!=n: continue
   for (t,b,m,prev),gt in zip(mk,p['types']):
    if t=='CAND': c[gt]+=1; prevc[prev][gt]+=1
 if c: print('CAND',cand,dict(c),'prev', {k:dict(v) for k,v in prevc.items()})
# ambiguous placeholders context: prev mnemonic -> gt
for amb in ['LOAD_LOCAL_ADDR_C','LOAD_GLOBAL_ADDR_C','LOAD_ARRAY_ELEM_ADDR_B','LOAD_LOCAL_ADDR_B','ARG_FRAME_STORE_B']:
 prevc=collections.defaultdict(collections.Counter)
 for p in full:
  n=len(p['types'])
  for cs in p['caller_seq']:
   if cs['nargs']!=n: continue
   mk=extract(cs['seq'])
   if len(mk)!=n: continue
   for (t,b,m,prev),gt in zip(mk,p['types']):
    if m==amb and t is None: prevc[prev][gt]+=1
 print('AMB',amb,{k:dict(v) for k,v in sorted(prevc.items())})
