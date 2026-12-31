import pickle, collections
rows=pickle.load(open('../../work_v38/d_form/rows_after.pkl','rb'))
# form fields
print(rows[0].keys(), rows[0]['forms'][0].keys())
f=rows[0]['forms'][0]; print({k:(str(v)[:200]) for k,v in f.items() if k!='controls'})
c=f['controls'][0]; print(c.keys())
print({k:str(v)[:300] for k,v in c.items()})
