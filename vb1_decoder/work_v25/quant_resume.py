import sys,os,json,time
sys.path.insert(0,'work_v25/e_blind')
import quant_v25 as Q
Q.init(os.path.abspath('vb1_decoder.py'))
plan=Q.plan206()
done={}
# seed from parts 0,1 (stride4)
for part in (0,1):
    try:
        data=json.load(open(f'work_v25/quant_part{part}.json'))
        for j,r in enumerate(data): done[part+4*j]=r
    except Exception as e: print('seed',part,e)
path='work_v25/quant_done.jsonl'
if os.path.exists(path):
    for line in open(path):
        r=json.loads(line); done[r['_idx']]=r
print('done',len(done),flush=True)
start=time.time()
with open(path,'a') as f:
    for idx in range(206):
        if idx in done: continue
        if time.time()-start>95: break
        t=time.time(); r=Q.one(plan[idx]); r['_idx']=idx
        f.write(json.dumps(r,ensure_ascii=False)+'\n'); f.flush(); done[idx]=r
        print(idx,plan[idx][0],round(time.time()-t,1),'done',len(done),flush=True)
print('TOTAL_DONE',len(done))
