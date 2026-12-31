#!/usr/bin/env python3
"""v40C 受影響子集+主31 量化（全494 quant_v40.py 背景並行）。
子集=v39 quant 中 family/GUESS/NO_OBJ reason 樣本 + main31。"""
import json, os, sys, collections
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from quant_v40 import plan353, init, one
v39=json.load(open(os.path.join(HERE,'..','..','work_v39','quant_v39.json')))
affected=set()
for s in v39['samples']:
    if any(k=='family' or 'GUESS' in k or 'NO_OBJ' in k for k in (s.get('reasons') or {})):
        affected.add((s['name'],s['rel'],s['group']))
plan=[it for it in plan353() if (it[0],it[1],it[3]) in affected or it[3]=='main31']
print('subset plan',len(plan),'affected',len(affected),flush=True)
if __name__=='__main__':
    with Pool(2,initializer=init,initargs=(os.path.join(HERE,'vb1_decoder.py'),)) as pool:
        rows=list(pool.imap_unordered(one,plan,chunksize=1))
    json.dump(rows,open(os.path.join(HERE,'quant_subset.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    old={(s['name'],s['rel'],s['group']):s for s in v39['samples']}
    for label,pred in (('affected',lambda s:(s['name'],s['rel'],s['group']) in affected),
                       ('main31',lambda s:s['group']=='main31'),
                       ('subset_all',lambda s:True)):
        ss=[s for s in rows if pred(s) and 'error' not in s]
        oo=[old[(s['name'],s['rel'],s['group'])] for s in ss]
        def agg(xx): return (sum(x['restored'] or 0 for x in xx),sum(x['statements'] or 0 for x in xx),sum(x['desyncs'] or 0 for x in xx))
        a,b=agg(oo),agg(ss)
        print(label,len(ss),f"{a[0]}/{a[1]}={100*a[0]/a[1]:.2f}% desync{a[2]} -> {b[0]}/{b[1]}={100*b[0]/b[1]:.2f}% desync{b[2]} restored{b[0]-a[0]:+d} stmt{b[1]-a[1]:+d}")
    imp=[];reg=[]
    for s in rows:
        o=old[(s['name'],s['rel'],s['group'])]
        d=(s['restored'] or 0)-(o['restored'] or 0)
        if d>0: imp.append((d,s['name'],s['ver'],o['restored'],s['restored'],s['statements']))
        if d<0: reg.append((d,s['name'],s['ver'],o['restored'],s['restored'],s['statements']))
    print('improved',len(imp),sorted(imp,reverse=True))
    print('regressed',len(reg),reg)
    rc=collections.Counter()
    for s in rows: rc.update(s.get('reasons') or {})
    print('subset reasons',rc.most_common())
    print('errors',[s for s in rows if 'error' in s])
