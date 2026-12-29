import sys,os,time
sys.path.insert(0,'work_v25/e_blind')
import quant_v25 as Q
Q.init(os.path.abspath('vb1_decoder.py'))
plan=Q.plan206()
for idx in range(2,206,8):
    t=time.time(); r=Q.one(plan[idx]); print(idx,plan[idx][0],round(time.time()-t,1),r.get('statements'),flush=True)
