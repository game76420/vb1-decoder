import json,collections
old=json.load(open('work_v27/a_sig/procs_mainblind.json'))
shown=collections.Counter()
for p in old:
 seq=p['insns']
 for i,(m,ops) in enumerate(seq):
  if m=='LOAD_LOCAL_FAR' and i+1<len(seq) and seq[i+1][0] in ('PUSH_2','PUSH_TYPE_8002') and shown[seq[i+1][0]]<3:
   shown[seq[i+1][0]]+=1
   print(p['sample'],p['name'],p['event'],p['types'],seq[max(0,i-3):i+8])
  if m=='LOAD_LOCAL_DESC_FAR' and shown['desc']<2:
   shown['desc']+=1; print(p['sample'],p['name'],p['event'],seq[max(0,i-3):i+8])
