import json, collections, sys, os, itertools
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from argtype2 import solve_widths
rows=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'calls_census.json')))
calls=[c for r in rows for c in r.get('calls') or []]
def alignments(c):
    p=list(c['popped'])
    if 'return' in p:
        p.remove('return')
        if len(p)==c['nargs']-1:
            for i in range(c['nargs']):
                yield p[:i]+[None]+p[i:]
            return
    yield p
def solve_call(c):
    sols=set()
    for kinds in alignments(c):
        for w in solve_widths(c['nargs'],c['frame'],c['fixups'],kinds):
            # string positions from fixups
            starts={}; acc=0
            for i in range(c['nargs']-1,-1,-1):
                starts[i]=acc; acc+=w[i]
            strpos=tuple(i for i in range(c['nargs']) if starts[i] in c['fixups'])
            sols.add((tuple(kinds),w,strpos))
    return sols
stat=collections.Counter()
per_decl=collections.defaultdict(list)
for c in calls:
    sols=solve_call(c)
    # 唯一 widths+strpos（kinds 可不同）
    ws={(w,sp) for _,w,sp in sols}
    stat['unique' if len(ws)==1 else 'multi' if ws else 'none']+=1
    if len(ws)==1:
        w,sp=next(iter(ws))
        kinds=[k for k,ww,ss in sols if (ww,ss)==(w,sp)][0]
        per_decl[(c['sample'],c['desc'],c['name'],c['dll'])].append(
            dict(nargs=c['nargs'],frame=c['frame'],widths=w,strpos=sp,kinds=kinds))
print('calls solve',stat)
# per declare instance aggregation
decl_stat=collections.Counter(); examples=[]
for key,cs in per_decl.items():
    nargs_set={c['nargs'] for c in cs}
    if len(nargs_set)!=1:
        decl_stat['nargs_conflict']+=1; continue
    nargs=nargs_set.pop()
    pos_ok=[]
    for i in range(nargs):
        widths={c['widths'][i] for c in cs}
        strs={i in c['strpos'] for c in cs}
        kinds={ (c['kinds'][i] or 'missing') for c in cs}
        pos_ok.append((widths,strs,kinds))
    if all(len(w)==1 for w,_,_ in pos_ok):
        decl_stat['all_widths_unique']+=1
    else:
        decl_stat['width_conflict']+=1
        if len(examples)<10: examples.append((key,pos_ok))
print('decl instances with solved calls',len(per_decl),decl_stat)
for e in examples: print(e)
json.dump({str(k):v for k,v in per_decl.items()},
          open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'per_decl.json'),'w'),ensure_ascii=False)
