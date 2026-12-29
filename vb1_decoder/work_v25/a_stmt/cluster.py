import json,collections
d=json.load(open('harvest_vb23.json'))
stmts=[s for r in d for s in r['stmts']]
print('stmts',len(stmts),'partial',sum(s['partial'] for s in stmts))
# token freq in partial stmts by delta reason
for reason in ['family','unknown','comment_only','expr_operand_lost','call_unresolved','call_indirect_unresolved','underflow:call_arg','underflow:field_base','underflow:field_val','digit_method_receiver_lost','underflow:binop','underflow:array_idx']:
 c=collections.Counter(); ex={}
 for s in stmts:
  if s['delta'].get(reason):
   for tok,m,ops in s['insns']:
    key=(s['ver'],tok,m)
    c[key]+=1; ex.setdefault(key,s)
 print(f"\n== {reason} stmts={sum(1 for s in stmts if s['delta'].get(reason))}")
 for (ver,tok,m),v in c.most_common(25):
  s=ex[(ver,tok,m)]
  print(v,f"VB{ver}",hex(tok),m,"|",s['sample'],s['proc'],"|",s['parts'][:2],"|",[x[1] for x in s['insns']][:14])
# guess families examples
print("\n== GUESS examples")
seen=set()
for s in stmts:
 for tok,m,ops in s['insns']:
  if m and 'GUESS' in m and (s['ver'],tok) not in seen:
   seen.add((s['ver'],tok))
   print(f"VB{s['ver']}",hex(tok),m,ops,"|",s['sample'],"|",s['parts'][:2],"|",[(x[1],x[2]) for x in s['insns']][:16])
