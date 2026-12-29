import json, collections, sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from argtype2 import solve_widths
rows=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'calls_census.json')))
calls=[c for r in rows for c in r.get('calls') or []]
print('calls',len(calls),'ver',collections.Counter(c['ver'] for c in calls))
print('frame None',sum(1 for c in calls if c['frame'] is None))
print('popped contains return',sum(1 for c in calls if 'return' in c['popped']))
print('below return',sum(1 for c in calls if c['below']=='return'))
# 對齊：popped 含 return => 實際引數 = popped 去 return（缺最後引數?）; 不含 => popped 即引數
def align(c):
    p=list(c['popped'])
    if 'return' in p:
        p.remove('return')
        # 缺一引數，補 None 於尾（假設缺最後）
        return p+[None]*(c['nargs']-len(p)), 'missing'
    return p,'full'
stat=collections.Counter(); examples=collections.defaultdict(list)
for c in calls:
    kinds,mode=align(c)
    sols=solve_widths(c['nargs'],c['frame'],c['fixups'],kinds)
    key=(mode,'unique' if len(sols)==1 else 'multi' if sols else 'none')
    stat[key]+=1
    if key[1]!='unique' and len(examples[key])<8:
        examples[key].append((c['sample'],c['name'],c['nargs'],c['frame'],c['fixups'],kinds,sols[:3]))
print(stat)
for k,v in examples.items():
    print(k)
    for e in v: print(' ',e)
# 已知 API 檢查
for nm in ['BitBlt','GetPrivateProfileString','WritePrivateProfileString','GetPrivateProfileInt','sndPlaySound','MoveTo','CreatePen','WinHelp','SendMessage','GetWindowText','Escape']:
    cs=[c for c in calls if c['name']==nm]
    sigs=collections.Counter()
    for c in cs:
        kinds,mode=align(c); sols=solve_widths(c['nargs'],c['frame'],c['fixups'],kinds)
        sigs[(tuple(kinds),tuple(sols[0]) if len(sols)==1 else ('nsol',len(sols)))]+=1
    print(nm,len(cs),sigs.most_common(4))
