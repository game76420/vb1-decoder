import probe_decode as P, struct, collections, json
freq=collections.Counter(); oplens={}
for name,rel in P.SAMPLES:
 procs,unres=P.procs_of(f"{P.ROOT}/{rel}")
 for seg,start,end,b in procs:
  toks=P.decode_proc(seg,start,end,b)
  if not toks: continue
  for pos,tok,oplen,proven in toks:
   if proven: freq[tok]+=1; oplens.setdefault(tok,set()).add(oplen)
print("distinct proven tokens",len(freq),"total",sum(freq.values()))
json.dump({hex(k):v for k,v in freq.most_common()},open('token_freq.json','w'),indent=0)
for tok,c in freq.most_common(120):
 print(f"{tok:04x} {c} oplens={sorted(oplens[tok])[:6]}")
