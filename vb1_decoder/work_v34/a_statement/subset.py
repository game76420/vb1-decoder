#!/usr/bin/env python3
import json, sys, os
from multiprocessing import Pool
import quant374 as Q
NAMES=sys.argv[2].split(',')
def main():
    dec=os.path.abspath(sys.argv[1])
    plan=[x for x in Q.plan353() if x[0] in NAMES]
    print('plan',[(x[0],x[2]) for x in plan],flush=True)
    with Pool(4,initializer=Q.init,initargs=(dec,)) as pool:
        res=pool.map(Q.one,plan)
    base={s['name']:s for s in json.load(open('../../work_v33/quant_v33.json'))['samples']}
    for r in res:
        b=base.get(r['name'],{})
        print(r['name'],'ver',r['ver'],'stmt',b.get('statements'),'->',r.get('statements'),
              'rest',b.get('restored'),'->',r.get('restored'),
              'desync',r.get('desyncs'),'err',r.get('error'))
        br=b.get('reasons') or {}; rr=r.get('reasons') or {}
        for k in sorted(set(br)|set(rr)):
            if br.get(k,0)!=rr.get(k,0): print('   ',k,br.get(k,0),'->',rr.get(k,0))
    json.dump(res,open('subset_result.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__': main()
