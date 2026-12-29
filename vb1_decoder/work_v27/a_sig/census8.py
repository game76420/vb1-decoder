import json,collections
exec(open('work_v27/a_sig/census6.py').read().split("# event validation")[0])
# proc order as in dump per sample+mod; interval of unique ops
mods=collections.defaultdict(list)
for idx,p in enumerate(P): mods[(p['sample'],p['mod'])].append((idx,p))
stat=collections.Counter()
for key,lst in mods.items():
 prev_max=None; prev_idx=None
 for idx,p in lst:
  ops=uniq_ops(p)
  if not ops: continue
  lo,hi=min(ops),max(ops)
  if prev_max is not None:
   stat['pairs']+=1
   stat['ordered' if lo>prev_max else 'overlap_or_before']+=1
   if lo>prev_max: stat['gap_'+str(min(lo-prev_max,20))]+=1
  prev_max=max(prev_max or hi,hi)
print(stat.most_common(30))
# examples BlackBox Form1 intervals
for idx,p in mods[('BlackBox10','Form1')]:
 ops=uniq_ops(p)
 print(p['name'],p['event'],p['nparam'],sorted(ops)[:16])
