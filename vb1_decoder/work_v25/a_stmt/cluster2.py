import json,collections
d=json.load(open('harvest_vb23.json')); stmts=[s for r in d for s in r['stmts']]
def show(title,pred):
 c=collections.Counter(); ex={}
 for s in stmts:
  for tok,m,ops in s['insns']:
   if pred(s,tok,m):
    k=(s['ver'],tok,m); c[k]+=1; ex.setdefault(k,(s,ops))
 print(f"\n== {title} total={sum(c.values())} distinct={len(c)}")
 for (ver,tok,m),v in c.most_common(60):
  s,ops=ex[(ver,tok,m)]
  print(v,f"VB{ver}",hex(tok),m,ops,"|",s['sample'],s['proc'],"|",s['parts'][:2],"|",[x[1] for x in s['insns']][:16],"delta",s['delta'])
show("FAMILY",lambda s,t,m: m and m.endswith("_FAMILY"))
show("UNKNOWN",lambda s,t,m: not m)
show("GUESS",lambda s,t,m: m and "GUESS" in m)
# comment_only shapes
c=collections.Counter(); ex={}
for s in stmts:
 if s['delta'].get('comment_only'):
  k=(s['ver'],tuple(x[1] for x in s['insns'])); c[k]+=1; ex.setdefault(k,s)
print("\n== comment_only shapes",sum(c.values()))
for k,v in c.most_common(40): print(v,k,"|",ex[k]['sample'],ex[k]['parts'][:2])
# other reasons shapes (mnemonic tuple)
for reason in ['expr_operand_lost','call_unresolved','call_indirect_unresolved','underflow:call_arg','underflow:field_base','digit_method_receiver_lost','underflow:binop','underflow:array_idx','bare_residual_unconsumed']:
 c=collections.Counter(); ex={}
 for s in stmts:
  if s['delta'].get(reason):
   k=(s['ver'],tuple(x[1] for x in s['insns'])); c[k]+=1; ex.setdefault(k,s)
 print(f"\n== {reason} shapes stmts={sum(c.values())}")
 for k,v in c.most_common(15): print(v,k,"|",ex[k]['sample'],ex[k]['parts'][:2])
