import os,sys,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import quant_v35a as q
from multiprocessing import Pool
plan=q.plan353()
i=int(sys.argv[1]); n=int(sys.argv[2]) if len(sys.argv)>2 else 50
chunk=plan[i*n:(i+1)*n]
print("chunk",i,len(chunk),flush=True)
with Pool(4,initializer=q.init,initargs=(os.path.abspath("vb1_decoder.py"),)) as pool:
    res=pool.map(q.one,chunk)
json.dump(res,open(f"quant_chunks/chunk_{i:02d}.json","w"),ensure_ascii=False,indent=1)
print("done",i,sum(s.get("restored") or 0 for s in res),flush=True)
