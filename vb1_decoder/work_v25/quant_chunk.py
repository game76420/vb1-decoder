import sys, json, os
sys.path.insert(0,'work_v25/e_blind')
import quant_v25 as Q
Q.init(os.path.abspath('vb1_decoder.py'))
plan=Q.plan206()
i=int(sys.argv[1]); n=int(sys.argv[2])
chunk=plan[i::n]
out=[Q.one(x) for x in chunk]
json.dump(out,open(f'work_v25/quant_part{i}.json','w'),ensure_ascii=False)
print(i,len(out),sum(1 for s in out if 'error' in s))
