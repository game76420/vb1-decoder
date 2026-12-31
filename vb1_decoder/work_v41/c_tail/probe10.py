exec(open('probe_wingen.py').read().split("for name,rel")[0])
ne,h,seg_data,info,counts=setup('work_v40/f_blind/samples/cica199603d2_wgnupdt4/extracted/WINGEN.EXE',3,'work_v6/runtime/VBRUN300.DLL')
for d in seg_data:
 if d['seg']['index'] in (7,8): print('seg',d['seg']['index'],'proc starts',[p['start'] for p in d['procs']])
recs=[(desc,w[12],w[18]) for desc,w in info['proc_records'].items() if w[10]==8040]
print('w10=8040 recs',len(recs),sorted(recs,key=lambda x:x[1]))
# chain from 8104
cur=8104; seen=[]
while cur!=0xffff and cur not in seen:
 w=info['proc_records'].get(cur) or info['ext_records'].get(cur)
 if w is None: print('chain stop nonrec',cur); break
 seen.append((cur,w[10],w[12])); cur=w[13]
print('chain len',len(seen),seen[:50])
